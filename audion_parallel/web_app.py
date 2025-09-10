#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
간단한 웹 인터페이스: 파일 업로드와 URL 입력을 통한 동적 처리
"""

import os
import asyncio
from pathlib import Path
from typing import List, Optional
from fastapi import FastAPI, Request, Form, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn
from dotenv import load_dotenv

from .core.simple_processor import process_tasks_and_save, Task

# .env 파일 로드
load_dotenv()

app = FastAPI(title="Audion Parallel Processor Web UI", version="1.0.0")

# 템플릿 설정
templates = Jinja2Templates(directory="templates")

# 정적 파일 설정 (CSS, JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# 기본 설정 (환경변수에서 로드, 기본값 없음)
DEFAULT_API_KEY = os.getenv("API_KEY", "")
DEFAULT_BASE_URL = os.getenv("BASE_URL", "")
DEFAULT_FLOW = os.getenv("FLOW", "")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """메인 페이지"""
    return templates.TemplateResponse("index.html", {
        "request": request,
        "default_api_key": DEFAULT_API_KEY,
        "default_base_url": DEFAULT_BASE_URL,
        "default_flow": DEFAULT_FLOW
    })


@app.post("/process")
async def process_files(
    request: Request,
    api_key: str = Form(...),
    base_url: str = Form(...),
    flow: str = Form(...),
    files: List[UploadFile] = File(default=[]),
    urls: str = Form(default=""),
    uris: str = Form(default=""),
):
    """파일, URL, URI를 처리"""
    try:
        # URL 목록 파싱 (줄바꿈으로 구분)
        url_list = [url.strip() for url in urls.split('\n') if url.strip()]
        # URI 목록 파싱 (줄바꿈으로 구분)
        uri_list = [uri.strip() for uri in uris.split('\n') if uri.strip()]
        
        # 작업 목록 생성
        tasks = []
        
        # 파일 작업 추가
        for i, file in enumerate(files):
            if file.filename:
                # 업로드된 파일을 임시로 저장
                temp_path = f"temp_uploads/{file.filename}"
                os.makedirs("temp_uploads", exist_ok=True)
                with open(temp_path, "wb") as f:
                    content = await file.read()
                    f.write(content)
                tasks.append(Task(flow=flow, input_type="file", input=temp_path))
        
        # URL 작업 추가
        for url in url_list:
            tasks.append(Task(flow=flow, input_type="url", input=url))
        
        # URI 작업 추가
        for uri in uri_list:
            tasks.append(Task(flow=flow, input_type="uri", input=uri))
        
        if not tasks:
            raise HTTPException(status_code=400, detail="처리할 파일, URL, 또는 URI가 없습니다.")
        
        # 최대 5개로 제한
        tasks = tasks[:5]
        
        # 처리 실행
        result_paths = await process_tasks_and_save(
            api_key=api_key,
            base_url=base_url,
            tasks=tasks,
            results_dir="results"
        )
        
        # 결과 파일 내용 읽기
        results = []
        for i, path in enumerate(result_paths):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    import json
                    content = json.load(f)
                    results.append({
                        "index": i + 1,
                        "path": str(path),
                        "content": content
                    })
            except Exception as e:
                results.append({
                    "index": i + 1,
                    "path": str(path),
                    "error": str(e)
                })
        
        return JSONResponse({
            "success": True,
            "message": f"{len(tasks)}개 작업 처리 완료",
            "results": results
        })
        
    except Exception as e:
        return JSONResponse({
            "success": False,
            "error": str(e)
        }, status_code=500)


@app.get("/results/{filename}")
async def get_result(filename: str):
    """결과 파일 다운로드"""
    file_path = Path("results") / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="파일을 찾을 수 없습니다.")
    
    from fastapi.responses import FileResponse
    return FileResponse(file_path, filename=filename)


def main():
    """웹 서버 실행"""
    # 필요한 디렉토리 생성
    os.makedirs("templates", exist_ok=True)
    os.makedirs("static", exist_ok=True)
    os.makedirs("results", exist_ok=True)
    os.makedirs("temp_uploads", exist_ok=True)
    
    # HTML 템플릿 생성
    create_templates()
    
    # 서버 실행
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)


def create_templates():
    """HTML 템플릿 생성"""
    html_content = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Audion Parallel Processor</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
            margin-bottom: 30px;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #555;
        }
        input[type="text"], input[type="file"], textarea {
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 5px;
            font-size: 14px;
        }
        input[type="file"] {
            padding: 5px;
        }
        textarea {
            height: 100px;
            resize: vertical;
        }
        button {
            background-color: #007bff;
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            width: 100%;
        }
        button:hover {
            background-color: #0056b3;
        }
        button:disabled {
            background-color: #ccc;
            cursor: not-allowed;
        }
        .results {
            margin-top: 30px;
            padding: 20px;
            background-color: #f8f9fa;
            border-radius: 5px;
            display: none;
        }
        .result-item {
            margin-bottom: 15px;
            padding: 15px;
            background: white;
            border-radius: 5px;
            border-left: 4px solid #007bff;
        }
        .result-item.error {
            border-left-color: #dc3545;
        }
        .result-item.success {
            border-left-color: #28a745;
        }
        .loading {
            text-align: center;
            color: #666;
            font-style: italic;
        }
        .error {
            color: #dc3545;
            background-color: #f8d7da;
            padding: 10px;
            border-radius: 5px;
            margin-top: 10px;
        }
        .success {
            color: #28a745;
            background-color: #d4edda;
            padding: 10px;
            border-radius: 5px;
            margin-top: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎵 Audion Parallel Processor</h1>
        
        <form id="processForm" enctype="multipart/form-data">
            <div class="form-group">
                <label for="api_key">API Key:</label>
                <input type="text" id="api_key" name="api_key" value="{{ default_api_key }}" required>
            </div>
            
            <div class="form-group">
                <label for="base_url">Base URL:</label>
                <input type="text" id="base_url" name="base_url" value="{{ default_base_url }}" required>
            </div>
            
            <div class="form-group">
                <label for="flow">Flow:</label>
                <input type="text" id="flow" name="flow" value="{{ default_flow }}" required>
            </div>
            
            <div class="form-group">
                <label for="files">파일 업로드 (최대 5개):</label>
                <input type="file" id="files" name="files" multiple accept=".wav,.mp3,.m4a,.ogg,.flac,.aac,.wma,.mp4,.mov,.avi,.mkv,.webm">
            </div>
            
            <div class="form-group">
                <label for="urls">URL 목록 (줄바꿈으로 구분):</label>
                <textarea id="urls" name="urls" placeholder="https://www.youtube.com/watch?v=...&#10;https://example.com/audio.mp3"></textarea>
            </div>
            
            <div class="form-group">
                <label for="uris">URI 목록 (줄바꿈으로 구분):</label>
                <textarea id="uris" name="uris" placeholder="uri://path/to/file&#10;uri://another/path"></textarea>
            </div>
            
            <button type="submit" id="submitBtn">처리 시작</button>
        </form>
        
        <div id="loading" class="loading" style="display: none;">
            처리 중입니다... (최대 10분 소요)
        </div>
        
        <div id="results" class="results">
            <h3>처리 결과</h3>
            <div id="resultList"></div>
        </div>
    </div>

    <script>
        document.getElementById('processForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const submitBtn = document.getElementById('submitBtn');
            const loading = document.getElementById('loading');
            const results = document.getElementById('results');
            const resultList = document.getElementById('resultList');
            
            // UI 상태 변경
            submitBtn.disabled = true;
            submitBtn.textContent = '처리 중...';
            loading.style.display = 'block';
            results.style.display = 'none';
            resultList.innerHTML = '';
            
            try {
                const response = await fetch('/process', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                
                if (data.success) {
                    // 성공 메시지
                    resultList.innerHTML = '<div class="success">' + data.message + '</div>';
                    
                    // 결과 표시
                    data.results.forEach(result => {
                        const div = document.createElement('div');
                        div.className = 'result-item';
                        
                        if (result.error) {
                            div.classList.add('error');
                            div.innerHTML = `
                                <strong>작업 ${result.index}:</strong> 오류<br>
                                <small>${result.error}</small>
                            `;
                        } else {
                            div.classList.add('success');
                            div.innerHTML = `
                                <strong>작업 ${result.index}:</strong> 완료<br>
                                <small>파일: ${result.path}</small><br>
                                <a href="/results/${result.path.split('/').pop()}" target="_blank">결과 다운로드</a>
                            `;
                        }
                        resultList.appendChild(div);
                    });
                } else {
                    resultList.innerHTML = '<div class="error">오류: ' + data.error + '</div>';
                }
                
                results.style.display = 'block';
                
            } catch (error) {
                resultList.innerHTML = '<div class="error">요청 실패: ' + error.message + '</div>';
                results.style.display = 'block';
            } finally {
                submitBtn.disabled = false;
                submitBtn.textContent = '처리 시작';
                loading.style.display = 'none';
            }
        });
    </script>
</body>
</html>
    """
    
    with open("templates/index.html", "w", encoding="utf-8") as f:
        f.write(html_content)


if __name__ == "__main__":
    main()
