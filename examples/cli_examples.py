#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
CLI 사용 예제를 위한 샘플 파일 생성기
"""

import json
from pathlib import Path


def create_sample_files():
    """CLI 예제를 위한 샘플 파일들 생성"""
    
    # 예제 디렉토리 생성
    examples_dir = Path(__file__).parent
    
    # URL 목록 파일 생성
    urls = [
        "https://www.youtube.com/watch?v=dU3rsfsty-s",
        "https://youtu.be/gp0dKNgbldA?feature=shared", 
        "https://www.youtube.com/watch?v=another_video_1",
        "https://www.youtube.com/watch?v=another_video_2",
        "https://www.youtube.com/watch?v=another_video_3"
    ]
    
    urls_file = examples_dir / "sample_urls.txt"
    with open(urls_file, "w", encoding="utf-8") as f:
        for url in urls:
            f.write(f"{url}\n")
    
    print(f"URL 목록 파일 생성: {urls_file}")
    
    # 파일 경로 목록 생성
    files = [
        "audio_files/music1.mp3",
        "audio_files/music2.wav",
        "audio_files/music3.flac",
        "audio_files/speech1.m4a",
        "audio_files/speech2.mp3"
    ]
    
    files_file = examples_dir / "sample_files.txt"
    with open(files_file, "w", encoding="utf-8") as f:
        for file_path in files:
            f.write(f"{file_path}\n")
    
    print(f"파일 목록 파일 생성: {files_file}")
    
    # CLI 사용 예제 스크립트 생성
    cli_examples = """#!/bin/bash
# Audion Parallel Processor CLI 사용 예제

# API 키 설정 (실제 키로 변경 필요)
API_KEY="your-api-key-here"

echo "=== Audion Parallel Processor CLI 예제 ==="
echo "주의: API_KEY 변수를 실제 키로 변경하세요"
echo ""

# 1. 단일 URL 처리
echo "1. 단일 URL 처리:"
echo "audion-parallel single --api-key $API_KEY --flow audion_vu --input 'https://www.youtube.com/watch?v=dU3rsfsty-s'"
echo ""

# 2. 단일 파일 처리
echo "2. 단일 파일 처리:"
echo "audion-parallel single --api-key $API_KEY --flow audion_vu --input audio.mp3 --input-type file"
echo ""

# 3. URL 배치 처리 (동기)
echo "3. URL 배치 처리 (Thread 기반):"
echo "audion-parallel batch --api-key $API_KEY --flow audion_vu --input-file sample_urls.txt --input-type url --max-workers 3"
echo ""

# 4. URL 배치 처리 (비동기) 
echo "4. URL 배치 처리 (비동기):"
echo "audion-parallel batch --api-key $API_KEY --flow audion_vu --input-file sample_urls.txt --input-type url --async --max-concurrent 5"
echo ""

# 5. 파일 배치 처리
echo "5. 파일 배치 처리:"
echo "audion-parallel batch --api-key $API_KEY --flow audion_vu --input-file sample_files.txt --input-type file --async"
echo ""

# 6. 디렉토리 처리
echo "6. 디렉토리 처리:"
echo "audion-parallel directory --api-key $API_KEY --flow audion_vu --directory ./audio_files --extensions .mp3 .wav .flac --recursive"
echo ""

# 7. 대용량 배치 처리
echo "7. 대용량 배치 처리 (청크 단위):"
echo "audion-parallel batch --api-key $API_KEY --flow audion_vu --input-file sample_urls.txt --input-type url --async --batch-size 3 --delay 1.0 --output results.json"
echo ""

# 8. 로그 레벨 설정
echo "8. 상세 로그와 함께 처리:"
echo "audion-parallel batch --api-key $API_KEY --flow audion_vu --input-file sample_urls.txt --input-type url --log-level DEBUG --output detailed_results.json"
echo ""

echo "=== 실제 실행 예제 (주석 해제하여 사용) ==="
echo "# 실제로 실행하려면 아래 명령어의 주석을 해제하고 API 키를 설정하세요"
echo ""
echo "# audion-parallel single --api-key YOUR_REAL_API_KEY --flow audion_vu --input 'https://www.youtube.com/watch?v=dU3rsfsty-s' --output single_result.json"
echo "# audion-parallel batch --api-key YOUR_REAL_API_KEY --flow audion_vu --input-file sample_urls.txt --input-type url --async --output batch_results.json"
"""
    
    cli_script = examples_dir / "cli_examples.sh"
    with open(cli_script, "w", encoding="utf-8") as f:
        f.write(cli_examples)
    
    # 실행 권한 부여 (Unix 계열 시스템에서)
    try:
        cli_script.chmod(0o755)
    except:
        pass  # Windows에서는 무시
    
    print(f"CLI 예제 스크립트 생성: {cli_script}")
    
    # Python에서 CLI 호출 예제
    python_cli_example = '''#!/usr/bin/env python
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
    print("\\n=== 배치 처리 예제 ===")
    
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
    print("\\n=== 디렉토리 처리 예제 ===")
    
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
        
        print(f"\\n=== 결과 분석 ===")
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
    
    print("\\n주의사항:")
    print("1. 'your-api-key-here'를 실제 API 키로 변경하세요")
    print("2. 실제 실행하려면 해당 함수의 주석을 해제하세요")
    print("3. 입력 파일과 디렉토리가 존재하는지 확인하세요")
'''
    
    python_cli_file = examples_dir / "python_cli_example.py"
    with open(python_cli_file, "w", encoding="utf-8") as f:
        f.write(python_cli_example)
    
    print(f"Python CLI 예제 생성: {python_cli_file}")
    
    # 설정 파일 예제
    config_example = {
        "api_key": "your-api-key-here",
        "base_url": "https://api.audion.ai",
        "timeout": 30.0,
        "max_concurrent": 5,
        "max_workers": 5,
        "batch_size": 10,
        "delay_between_batches": 1.0,
        "default_flow": "audion_vu",
        "output_directory": "./results",
        "log_level": "INFO"
    }
    
    config_file = examples_dir / "config_example.json"
    with open(config_file, "w", encoding="utf-8") as f:
        json.dump(config_example, f, indent=2)
    
    print(f"설정 파일 예제 생성: {config_file}")
    
    print("\n✅ 모든 예제 파일이 생성되었습니다!")
    print("\n사용법:")
    print("1. 'your-api-key-here'를 실제 Audion API 키로 변경")
    print("2. sample_urls.txt와 sample_files.txt를 실제 경로로 수정")
    print("3. cli_examples.sh 실행하여 CLI 사용법 확인")
    print("4. python_cli_example.py로 Python에서 CLI 호출 방법 확인")


if __name__ == "__main__":
    create_sample_files()
