#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Batch processing utilities for Audion Parallel Processor
"""

import asyncio
import json
import time
from pathlib import Path
from typing import List, Dict, Any, Optional, Union

from .logger import get_logger
from .config import ParallelConfig

logger = get_logger(__name__)


class BatchProcessor:
    """
    대용량 배치 처리를 위한 유틸리티 클래스
    """
    
    def __init__(
        self,
        client: Any,  # AsyncAudionClient 또는 ParallelAudionClient
        config: Optional[ParallelConfig] = None,
        batch_size: Optional[int] = None,
        delay_between_batches: Optional[float] = None,
        save_intermediate: bool = True,
        results_dir: str = "results"
    ):
        self.client = client
        self.config = config or ParallelConfig(api_key="dummy")
        self.batch_size = batch_size or self.config.batch_size
        self.delay_between_batches = delay_between_batches or self.config.delay_between_batches
        self.save_intermediate = save_intermediate
        self.results_dir = Path(results_dir)
        
        # 결과 디렉토리 생성
        self.results_dir.mkdir(exist_ok=True)
        
        logger.info(f"BatchProcessor 초기화 완료 - 배치 크기: {self.batch_size}")

    async def process_large_batch_async(
        self,
        tasks: List[Dict[str, str]],
        results_file: str = "batch_results.json"
    ) -> List[Dict[str, Any]]:
        """
        비동기 클라이언트용 대용량 배치 처리
        """
        all_results = []
        total_batches = (len(tasks) + self.batch_size - 1) // self.batch_size
        
        logger.info(f"비동기 대용량 배치 처리 시작: {len(tasks)}개 작업을 {total_batches}개 배치로 분할")
        
        for i in range(0, len(tasks), self.batch_size):
            batch_num = (i // self.batch_size) + 1
            batch_tasks = tasks[i:i + self.batch_size]
            
            logger.info(f"배치 {batch_num}/{total_batches} 처리 중... ({len(batch_tasks)}개 작업)")
            
            # 비동기 배치 처리
            batch_results = await self.client.process_batch(batch_tasks, show_progress=False)
            all_results.extend(batch_results)
            
            # 중간 결과 저장
            if self.save_intermediate:
                intermediate_file = self.results_dir / f"batch_{batch_num}_results.json"
                self._save_results(batch_results, str(intermediate_file))
            
            # 배치 간 지연
            if i + self.batch_size < len(tasks):
                await asyncio.sleep(self.delay_between_batches)
        
        # 최종 결과 저장
        final_file = self.results_dir / results_file
        self._save_results(all_results, str(final_file))
        logger.info(f"최종 결과가 {final_file}에 저장되었습니다.")
        
        return all_results

    def process_large_batch_sync(
        self,
        tasks: List[Dict[str, str]],
        results_file: str = "batch_results.json"
    ) -> List[Dict[str, Any]]:
        """
        동기 클라이언트용 대용량 배치 처리
        """
        all_results = []
        total_batches = (len(tasks) + self.batch_size - 1) // self.batch_size
        
        logger.info(f"동기 대용량 배치 처리 시작: {len(tasks)}개 작업을 {total_batches}개 배치로 분할")
        
        for i in range(0, len(tasks), self.batch_size):
            batch_num = (i // self.batch_size) + 1
            batch_tasks = tasks[i:i + self.batch_size]
            
            logger.info(f"배치 {batch_num}/{total_batches} 처리 중... ({len(batch_tasks)}개 작업)")
            
            # 동기 배치 처리
            batch_results = self.client.process_parallel(batch_tasks, show_progress=False)
            all_results.extend(batch_results)
            
            # 중간 결과 저장
            if self.save_intermediate:
                intermediate_file = self.results_dir / f"batch_{batch_num}_results.json"
                self._save_results(batch_results, str(intermediate_file))
            
            # 배치 간 지연
            if i + self.batch_size < len(tasks):
                time.sleep(self.delay_between_batches)
        
        # 최종 결과 저장
        final_file = self.results_dir / results_file
        self._save_results(all_results, str(final_file))
        logger.info(f"최종 결과가 {final_file}에 저장되었습니다.")
        
        return all_results

    def _save_results(self, results: List[Dict[str, Any]], file_path: str) -> None:
        """결과를 JSON 파일로 저장"""
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(results, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"결과 저장 실패 ({file_path}): {e}")

    def get_statistics(self, results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        처리 결과 통계 생성
        """
        if not results:
            return {"total": 0, "success": 0, "error": 0, "success_rate": 0.0}
        
        total = len(results)
        success = sum(1 for r in results if r.get("status") == "success")
        error = total - success
        success_rate = (success / total) * 100 if total > 0 else 0.0
        
        # 오류 타입별 분류
        error_types = {}
        for result in results:
            if result.get("status") == "error":
                error_msg = result.get("error", "Unknown error")
                error_type = error_msg.split(":")[0] if ":" in error_msg else error_msg
                error_types[error_type] = error_types.get(error_type, 0) + 1
        
        return {
            "total": total,
            "success": success,
            "error": error,
            "success_rate": round(success_rate, 2),
            "error_types": error_types
        }

    def create_report(
        self,
        results: List[Dict[str, Any]],
        report_file: str = "processing_report.json"
    ) -> Dict[str, Any]:
        """
        처리 보고서 생성
        """
        stats = self.get_statistics(results)
        
        # 처리 시간 정보 (만약 결과에 포함되어 있다면)
        processing_times = []
        for result in results:
            if "processing_time" in result:
                processing_times.append(result["processing_time"])
        
        report = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "statistics": stats,
            "configuration": {
                "batch_size": self.batch_size,
                "delay_between_batches": self.delay_between_batches,
                "save_intermediate": self.save_intermediate
            }
        }
        
        if processing_times:
            report["performance"] = {
                "avg_processing_time": sum(processing_times) / len(processing_times),
                "min_processing_time": min(processing_times),
                "max_processing_time": max(processing_times)
            }
        
        # 보고서 저장
        report_path = self.results_dir / report_file
        self._save_results([report], str(report_path))
        
        return report
