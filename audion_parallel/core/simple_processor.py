#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
단순 비동기 처리 코어: 요청 5개를 동시에 호출하고 각 결과를 개별 JSON 파일로 저장

요구사항:
- Authorization: Bearer {api_key}
- POST {base_url}/v1/go/api/flow
  - form: flow, input_type(file|url), input(파일의 경우 업로드 파일)
- 결과: content.documentId를 받아
  - GET {base_url}/v1/go/api/result/{documentId}/json 폴링 후 최종 JSON 저장
"""

from __future__ import annotations

import os
import json
import asyncio
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional

import aiohttp
값from dotenv import load_dotenv

from .logger import get_logger
from .config import AudionConfig

# .env 파일 로드
load_dotenv()

logger = get_logger(__name__)


@dataclass
class Task:
    flow: str
    input_type: str  # "file" | "url" | "uri"
    input: str       # 경로, URL, 또는 URI


async def _post_flow(
    cfg: AudionConfig,
    session: aiohttp.ClientSession,
    task: Task,
) -> Dict[str, Any]:
    url = f"{cfg.base_url}/v1/go/api/flow"
    headers = {"Authorization": f"Bearer {cfg.api_key}"}

    if task.input_type == "file":
        file_path = Path(task.input)
        if not file_path.exists():
            raise FileNotFoundError(f"파일을 찾을 수 없습니다: {task.input}")
        
        # 서버가 기대하는 multipart/form-data 형식 (파일 필드명을 'file'로)
        form = aiohttp.FormData()
        form.add_field("flow", task.flow)
        form.add_field("input_type", task.input_type)
        form.add_field("input", file_path.name)  # 파일명
        form.add_field("file", file_path.open("rb"), filename=file_path.name, content_type="application/octet-stream")
        
        async with session.post(url, headers=headers, data=form, timeout=aiohttp.ClientTimeout(total=cfg.timeout)) as resp:
            return await resp.json()
    elif task.input_type == "url":
        form = aiohttp.FormData()
        form.add_field("flow", task.flow)
        form.add_field("input_type", task.input_type)
        form.add_field("input", task.input)
        async with session.post(url, headers=headers, data=form, timeout=aiohttp.ClientTimeout(total=cfg.timeout)) as resp:
            return await resp.json()
    elif task.input_type == "uri":
        form = aiohttp.FormData()
        form.add_field("flow", task.flow)
        form.add_field("input_type", task.input_type)
        form.add_field("input", task.input)
        async with session.post(url, headers=headers, data=form, timeout=aiohttp.ClientTimeout(total=cfg.timeout)) as resp:
            return await resp.json()
    else:
        raise ValueError(f"지원하지 않는 입력 타입: {task.input_type}")


async def _poll_result(
    cfg: AudionConfig,
    session: aiohttp.ClientSession,
    document_id: str,
    max_wait_seconds: int = 600,  # 10분으로 증가
    poll_interval_seconds: float = 5.0,  # 5초마다 폴링
) -> Dict[str, Any]:
    headers = {"Authorization": f"Bearer {cfg.api_key}"}
    primary_url = f"{cfg.base_url}/v1/go/api/result/{document_id}/json"
    fallback_url = f"{cfg.base_url}/result/{document_id}/json"

    deadline = asyncio.get_event_loop().time() + max_wait_seconds
    while asyncio.get_event_loop().time() < deadline:
        for result_url in (primary_url, fallback_url):
            try:
                async with session.get(result_url, headers=headers, timeout=aiohttp.ClientTimeout(total=cfg.timeout)) as r:
                    if r.status == 200:
                        try:
                            return await r.json()
                        except Exception:
                            text = await r.text()
                            return {"raw": text}
            except Exception:
                pass
        await asyncio.sleep(poll_interval_seconds)
    raise TimeoutError(f"결과 대기 타임아웃: {max_wait_seconds}s (documentId={document_id})")


async def process_tasks_and_save(
    api_key: str,
    base_url: Optional[str],
    tasks: List[Task],
    results_dir: str = "results",
) -> List[Path]:
    if not tasks:
        return []

    cfg = AudionConfig(api_key=api_key, base_url=base_url or "http://localhost:8516")
    out_dir = Path(results_dir)
    out_dir.mkdir(exist_ok=True)

    async with aiohttp.ClientSession() as session:
        # 1) flow 호출들 병렬
        async def run_single(task: Task, idx: int) -> Path:
            try:
                init = await _post_flow(cfg, session, task)
                document_id = (
                    init.get("content", {}).get("documentId")
                    if isinstance(init.get("content"), dict)
                    else None
                ) or init.get("documentId")
                if not document_id:
                    # 문서 ID가 없으면 초기 응답 자체를 저장
                    result_path = out_dir / f"result_{idx}.json"
                    result_path.write_text(json.dumps(init, ensure_ascii=False, indent=2), encoding="utf-8")
                    return result_path

                final_json = await _poll_result(cfg, session, document_id)
                result_path = out_dir / f"result_{idx}.json"
                result_path.write_text(json.dumps(final_json, ensure_ascii=False, indent=2), encoding="utf-8")
                return result_path
            except Exception as e:
                err_path = out_dir / f"result_{idx}_error.json"
                err_path.write_text(json.dumps({"error": str(e)}, ensure_ascii=False, indent=2), encoding="utf-8")
                return err_path

        coros = [run_single(task, i + 1) for i, task in enumerate(tasks[:5])]
        return await asyncio.gather(*coros)


def main() -> None:
    """간단 실행 진입점: 환경변수만 사용, 기본 샘플 없음."""
    api_key = os.getenv("API_KEY")
    base_url = os.getenv("BASE_URL")
    flow = os.getenv("FLOW")
    
    # 필수 환경변수 검증
    if not api_key:
        logger.error("API_KEY 환경변수가 설정되지 않았습니다.")
        logger.info("사용법: API_KEY='your-api-key' audion-simple")
        return
    
    if not base_url:
        logger.error("BASE_URL 환경변수가 설정되지 않았습니다.")
        logger.info("사용법: BASE_URL='http://your-server:port' audion-simple")
        return
    
    if not flow:
        logger.error("FLOW 환경변수가 설정되지 않았습니다.")
        logger.info("사용법: FLOW='your-flow-name' audion-simple")
        return

    # 환경변수에서 입력 목록 가져오기 (쉼표로 구분)
    input_list = os.getenv("INPUTS", "").strip()
    if not input_list:
        logger.error("INPUTS 환경변수가 설정되지 않았습니다.")
        logger.info("사용법: INPUTS='file1.wav,https://example.com/audio.mp3,uri://path' audion-simple")
        return
    
    # 입력 파싱 및 타입 자동 감지
    inputs = [inp.strip() for inp in input_list.split(',') if inp.strip()]
    tasks = []
    
    for inp in inputs:
        if inp.startswith(("http://", "https://")):
            input_type = "url"
        elif inp.startswith("uri://"):
            input_type = "uri"
        else:
            # 파일 경로로 가정
            if Path(inp).exists():
                input_type = "file"
            else:
                logger.warning(f"파일을 찾을 수 없습니다: {inp}")
                continue
        
        tasks.append(Task(flow=flow, input_type=input_type, input=inp))
    
    if not tasks:
        logger.error("처리할 유효한 입력이 없습니다.")
        return
    
    # 최대 5개로 제한
    tasks = tasks[:5]

    logger.info(f"동시 처리 {len(tasks)}개 시작 (파일: {sum(1 for t in tasks if t.input_type == 'file')}개, URL: {sum(1 for t in tasks if t.input_type == 'url')}개, URI: {sum(1 for t in tasks if t.input_type == 'uri')}개)")
    paths = asyncio.run(process_tasks_and_save(api_key=api_key, base_url=base_url, tasks=tasks))
    logger.info("저장 완료:\n" + "\n".join(str(p) for p in paths))


if __name__ == "__main__":
    main()


