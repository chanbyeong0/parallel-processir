#!/bin/bash
# .env 파일을 사용한 실행 예시

# 1. CLI 방식 (환경변수로 입력 지정)
echo "=== CLI 방식 실행 ==="
INPUTS="examples/sample_1.wav,https://example.com/audio.mp3,uri://path/to/file" \
source .venv/bin/activate && audion-simple

echo ""
echo "=== 웹 UI 실행 ==="
# 2. 웹 UI 방식
source .venv/bin/activate && audion-web
