#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Python에서 CLI 호출 예제
"""

import subprocess
import json
from pathlib import Path

def run_cli_command(command_args, capture_output=True):
    """CLI 명령어 실행"""
    try:
        result = subprocess.run(
            command_args,
            capture_output=capture_output,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"명령어 실행 실패: {e}")
        return None

def example_single_processing():
    """단일 처리 예제"""
    print("=== 단일 처리 예제 ===")
    
    command = [
        "audion-parallel", "single",
        "--api-key", "your-api-key-here",
        "--flow", "audion_vu", 
        "--input", "https://www.youtube.com/watch?v=dU3rsfsty-s",
        "--output", "single_result.json"
    ]
    
    print(f"실행 명령어: {' '.join(command)}")
    
    # 실제 실행 (주석 해제하여 사용)
    # output = run_cli_command(command)
    # print(f"출력: {output}")

def example_batch_processing():
    """배치 처리 예제"""
    print("\n=== 배치 처리 예제 ===")
    
    command = [
        "audion-parallel", "batch",
        "--api-key", "your-api-key-here",
        "--flow", "audion_vu",
        "--input-file", "sample_urls.txt",
        "--input-type", "url",
        "--async",
        "--max-concurrent", "3",
        "--output", "batch_results.json"
    ]
    
    print(f"실행 명령어: {' '.join(command)}")
    
    # 실제 실행 (주석 해제하여 사용)
    # output = run_cli_command(command)
    # print(f"출력: {output}")

def example_directory_processing():
    """디렉토리 처리 예제"""
    print("\n=== 디렉토리 처리 예제 ===")
    
    command = [
        "audion-parallel", "directory",
        "--api-key", "your-api-key-here",
        "--flow", "audion_vu",
        "--directory", "./audio_files",
        "--extensions", ".mp3", ".wav", ".flac",
        "--recursive",
        "--async",
        "--output", "directory_results.json"
    ]
    
    print(f"실행 명령어: {' '.join(command)}")
    
    # 실제 실행 (주석 해제하여 사용)
    # output = run_cli_command(command)
    # print(f"출력: {output}")

def load_and_analyze_results(result_file):
    """결과 파일 로드 및 분석"""
    try:
        with open(result_file, 'r', encoding='utf-8') as f:
            results = json.load(f)
        
        total = len(results)
        success = sum(1 for r in results if r.get('status') == 'success')
        
        print(f"\n=== 결과 분석 ===")
        print(f"전체: {total}개")
        print(f"성공: {success}개")
        print(f"실패: {total - success}개")
        print(f"성공률: {(success/total)*100:.1f}%")
        
        return results
    except FileNotFoundError:
        print(f"결과 파일을 찾을 수 없습니다: {result_file}")
        return None

if __name__ == "__main__":
    print("Python에서 Audion Parallel Processor CLI 호출 예제")
    print("=" * 60)
    
    # 예제 실행 (실제 API 키 필요)
    example_single_processing()
    example_batch_processing() 
    example_directory_processing()
    
    print("\n주의사항:")
    print("1. 'your-api-key-here'를 실제 API 키로 변경하세요")
    print("2. 실제 실행하려면 해당 함수의 주석을 해제하세요")
    print("3. 입력 파일과 디렉토리가 존재하는지 확인하세요")
