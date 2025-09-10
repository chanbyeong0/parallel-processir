#!/bin/bash
# Audion Parallel Processor CLI 사용 예제

# API 키 설정 (실제 키로 변경 필요). 환경변수로 덮어쓸 수 있음
API_KEY=${API_KEY:-"mk-lZOIdQFIEqEDprqRyMyLuePCc6rgwSTGi63jrXLU73ap_yr8"}

# 스테이징 서버 베이스 URL (사용자 제공: localhost:8516 매핑)
BASE_URL=${BASE_URL:-"http://localhost:8516"}

echo "=== Audion Parallel Processor CLI 예제 ==="
echo "주의: API_KEY 변수를 실제 키로 변경하세요"
echo ""

# 1. 단일 URL 처리
echo "1. 단일 URL 처리:"
echo "audion-parallel single --api-key $API_KEY --flow audion_vu --input 'https://www.youtube.com/watch?v=dU3rsfsty-s'"
echo ""

# 2. 단일 파일 처리
echo "2. 단일 파일 처리:"
echo "audion-parallel single --api-key $API_KEY --base-url $BASE_URL --flow audion_vu --input examples/sample_1.wav --input-type file"
echo ""

# 3. URL 배치 처리 (동기)
echo "3. URL 배치 처리 (Thread 기반):"
echo "audion-parallel batch --api-key $API_KEY --base-url $BASE_URL --flow audion_vu --input-file sample_urls.txt --input-type url --max-workers 3"
echo ""

# 4. URL 배치 처리 (비동기) 
echo "4. URL 배치 처리 (비동기):"
echo "audion-parallel batch --api-key $API_KEY --base-url $BASE_URL --flow audion_vu --input-file sample_urls.txt --input-type url --async --max-concurrent 5"
echo ""

# 5. 파일 배치 처리
echo "5. 파일 배치 처리:"
echo "audion-parallel batch --api-key $API_KEY --base-url $BASE_URL --flow audion_vu --input-file sample_files.txt --input-type file --async"
echo ""

# 6. 디렉토리 처리
echo "6. 디렉토리 처리:"
echo "audion-parallel directory --api-key $API_KEY --base-url $BASE_URL --flow audion_vu --directory ./examples --extensions .wav --recursive"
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
