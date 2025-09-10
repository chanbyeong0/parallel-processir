# Audion Parallel Processor

Audion API를 사용한 병렬 오디오/비디오 처리 도구입니다.

## 설치

```bash
# 가상환경 생성 및 활성화
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 또는
.venv\Scripts\activate  # Windows

# 의존성 설치
pip install -r requirements.txt
```

## 환경 설정

1. `.env.example`을 `.env`로 복사:
```bash
cp .env.example .env
```

2. `.env` 파일을 편집하여 실제 값 설정:
```bash
# 필수 설정
API_KEY=your-actual-api-key
BASE_URL=http://your-server:port
FLOW=your-flow-name

# CLI 사용시 입력 목록
INPUTS=file1.wav,https://example.com/audio.mp3,uri://path/to/file
```

## 사용법

### 1. CLI 방식

```bash
# 환경변수 설정 후 실행
source .venv/bin/activate
audion-simple
```

### 2. 웹 UI 방식

```bash
# 웹 서버 실행
source .venv/bin/activate
audion-web
```

브라우저에서 `http://localhost:8000` 접속

## 지원하는 입력 타입

- **file**: 로컬 파일 경로
- **url**: HTTP/HTTPS URL (YouTube 등)
- **uri**: URI 프로토콜 경로

## 환경변수

| 변수명 | 필수 | 설명 | 예시 |
|--------|------|------|------|
| `API_KEY` | ✅ | Audion API 키 | `your-api-key` |
| `BASE_URL` | ✅ | API 서버 URL | `http://localhost:59005` |
| `FLOW` | ✅ | 플로우 이름 | `audion_vu` |
| `INPUTS` | CLI시 | 입력 목록 (쉼표 구분) | `file1.wav,url1,uri1` |
| `WEB_HOST` | ❌ | 웹 서버 호스트 | `0.0.0.0` |
| `WEB_PORT` | ❌ | 웹 서버 포트 | `8000` |

## 예시

```bash
# CLI로 파일과 URL 처리
INPUTS="sample.wav,https://youtube.com/watch?v=abc" \
API_KEY="your-key" \
BASE_URL="http://localhost:59005" \
FLOW="audion_vu" \
audion-simple
```