#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Audion Parallel Processor 기본 사용법 예제
"""

import asyncio
import sys
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
sys.path.insert(0, str(Path(__file__).parent.parent))

from audion_parallel import AsyncAudionClient, ParallelAudionClient, BatchProcessor


def example_sync_parallel():
    """Thread 기반 동기 병렬 처리 예제"""
    print("=== Thread 기반 병렬 처리 예제 ===")
    
    # 클라이언트 생성
    client = ParallelAudionClient(
        api_key="your-api-key-here",
        max_workers=3
    )
    
    # 처리할 작업 목록
    tasks = [
        {
            "flow": "audion_vu",
            "input_type": "url",
            "input": "https://www.youtube.com/watch?v=dU3rsfsty-s"
        },
        {
            "flow": "audion_vu",
            "input_type": "url",
            "input": "https://youtu.be/gp0dKNgbldA?feature=shared"
        },
        {
            "flow": "audion_vu",
            "input_type": "url",
            "input": "https://www.youtube.com/watch?v=another_video"
        }
    ]
    
    print(f"처리할 작업 수: {len(tasks)}")
    
    # 병렬 처리 실행
    results = client.process_parallel(tasks)
    
    # 결과 출력
    success_count = sum(1 for r in results if r["status"] == "success")
    print(f"처리 완료: {success_count}/{len(results)} 성공")
    
    return results


async def example_async_parallel():
    """비동기 병렬 처리 예제"""
    print("\n=== 비동기 병렬 처리 예제 ===")
    
    # 비동기 클라이언트 생성
    client = AsyncAudionClient(
        api_key="your-api-key-here",
        max_concurrent=5
    )
    
    # 처리할 작업 목록
    tasks = [
        {
            "flow": "audion_vu",
            "input_type": "url",
            "input": f"https://example.com/audio_{i}.mp3"
        }
        for i in range(1, 6)
    ]
    
    print(f"처리할 작업 수: {len(tasks)}")
    
    # 비동기 병렬 처리 실행
    results = await client.process_batch(tasks)
    
    # 결과 출력
    success_count = sum(1 for r in results if r["status"] == "success")
    print(f"처리 완료: {success_count}/{len(results)} 성공")
    
    return results


async def example_large_batch():
    """대용량 배치 처리 예제"""
    print("\n=== 대용량 배치 처리 예제 ===")
    
    client = AsyncAudionClient(
        api_key="your-api-key-here",
        max_concurrent=3
    )
    
    # BatchProcessor로 대용량 작업 처리
    processor = BatchProcessor(
        client=client,
        batch_size=5,
        delay_between_batches=1.0
    )
    
    # 많은 작업 생성
    large_tasks = [
        {
            "flow": "audion_vu",
            "input_type": "url",
            "input": f"https://example.com/audio_{i}.mp3"
        }
        for i in range(1, 16)  # 15개 작업
    ]
    
    print(f"처리할 작업 수: {len(large_tasks)}")
    
    # 대용량 배치 처리
    results = await processor.process_large_batch_async(large_tasks)
    
    # 통계 생성
    stats = processor.get_statistics(results)
    print(f"처리 통계: {stats}")
    
    # 보고서 생성
    report = processor.create_report(results)
    print(f"보고서 생성 완료: {report['timestamp']}")
    
    return results


def example_directory_processing():
    """디렉토리 처리 예제"""
    print("\n=== 디렉토리 처리 예제 ===")
    
    client = ParallelAudionClient(
        api_key="your-api-key-here",
        max_workers=3
    )
    
    # 가상의 디렉토리 처리 (실제 디렉토리가 있을 때 사용)
    directory_path = "./audio_files"
    
    print(f"처리할 디렉토리: {directory_path}")
    print("주의: 실제 디렉토리와 파일이 있어야 작동합니다.")
    
    try:
        # 특정 확장자의 파일만 처리
        results = client.process_files_from_directory(
            directory=directory_path,
            flow="audion_vu",
            file_extensions=[".mp3", ".wav", ".flac"],
            recursive=True  # 하위 디렉토리 포함
        )
        
        print(f"처리 완료: {len(results)}개 파일")
        return results
        
    except ValueError as e:
        print(f"디렉토리 처리 실패: {e}")
        return []


def example_chunked_processing():
    """청크 단위 처리 예제"""
    print("\n=== 청크 단위 처리 예제 ===")
    
    client = ParallelAudionClient(
        api_key="your-api-key-here",
        max_workers=2
    )
    
    # 많은 작업 생성
    tasks = [
        {
            "flow": "audion_vu",
            "input_type": "url",
            "input": f"https://example.com/audio_{i}.mp3"
        }
        for i in range(1, 11)  # 10개 작업
    ]
    
    print(f"처리할 작업 수: {len(tasks)}")
    
    # 청크 단위로 처리
    results = client.process_batch_with_chunks(
        tasks=tasks,
        chunk_size=3,           # 3개씩 묶어서 처리
        delay_between_chunks=0.5  # 청크 간 0.5초 지연
    )
    
    success_count = sum(1 for r in results if r["status"] == "success")
    print(f"청크 처리 완료: {success_count}/{len(results)} 성공")
    
    return results


async def main():
    """모든 예제 실행"""
    print("Audion Parallel Processor 사용 예제")
    print("=" * 50)
    
    # API 키 확인
    api_key_warning = """
⚠️  실제 사용하려면 다음을 수정하세요:
1. 'your-api-key-here'를 실제 Audion API 키로 변경
2. URL과 파일 경로를 실제 경로로 변경
3. API 서버 URL 확인
"""
    print(api_key_warning)
    
    try:
        # 1. Thread 기반 병렬 처리
        sync_results = example_sync_parallel()
        
        # 2. 비동기 병렬 처리
        async_results = await example_async_parallel()
        
        # 3. 대용량 배치 처리
        batch_results = await example_large_batch()
        
        # 4. 디렉토리 처리
        dir_results = example_directory_processing()
        
        # 5. 청크 단위 처리
        chunk_results = example_chunked_processing()
        
        print("\n=== 전체 예제 완료 ===")
        print("실제 API 호출을 위해서는 유효한 API 키와 입력을 사용하세요.")
        
    except Exception as e:
        print(f"예제 실행 중 오류: {e}")
        print("이는 예상된 오류입니다 (유효하지 않은 API 키 또는 입력 사용)")


if __name__ == "__main__":
    # 비동기 함수 실행
    asyncio.run(main())
