#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Media file utilities for Audion Parallel Processor
"""

import mimetypes
from pathlib import Path
from typing import Optional


def get_media_type(file_path: str) -> str:
    """
    파일 경로에서 미디어 타입을 추출합니다.
    
    Args:
        file_path: 파일 경로
        
    Returns:
        MIME 타입 문자열
    """
    # 파일 확장자 기반으로 MIME 타입 추측
    mime_type, _ = mimetypes.guess_type(file_path)
    
    if mime_type:
        return mime_type
    
    # 확장자별 수동 매핑
    file_ext = Path(file_path).suffix.lower()
    extension_map = {
        '.mp3': 'audio/mpeg',
        '.wav': 'audio/wav',
        '.flac': 'audio/flac',
        '.m4a': 'audio/mp4',
        '.aac': 'audio/aac',
        '.ogg': 'audio/ogg',
        '.wma': 'audio/x-ms-wma',
        '.mp4': 'video/mp4',
        '.avi': 'video/x-msvideo',
        '.mov': 'video/quicktime',
        '.mkv': 'video/x-matroska',
        '.webm': 'video/webm',
    }
    
    return extension_map.get(file_ext, 'application/octet-stream')


def is_audio_file(file_path: str) -> bool:
    """
    파일이 오디오 파일인지 확인합니다.
    
    Args:
        file_path: 파일 경로
        
    Returns:
        오디오 파일 여부
    """
    media_type = get_media_type(file_path)
    return media_type.startswith('audio/')


def is_video_file(file_path: str) -> bool:
    """
    파일이 비디오 파일인지 확인합니다.
    
    Args:
        file_path: 파일 경로
        
    Returns:
        비디오 파일 여부
    """
    media_type = get_media_type(file_path)
    return media_type.startswith('video/')


def validate_file_path(file_path: str) -> bool:
    """
    파일 경로가 유효한지 확인합니다.
    
    Args:
        file_path: 파일 경로
        
    Returns:
        파일 존재 여부
    """
    return Path(file_path).exists() and Path(file_path).is_file()


def get_file_size(file_path: str) -> Optional[int]:
    """
    파일 크기를 바이트 단위로 반환합니다.
    
    Args:
        file_path: 파일 경로
        
    Returns:
        파일 크기 (바이트) 또는 None
    """
    try:
        return Path(file_path).stat().st_size
    except (OSError, IOError):
        return None


def format_file_size(size_bytes: int) -> str:
    """
    파일 크기를 읽기 쉬운 형태로 포맷합니다.
    
    Args:
        size_bytes: 바이트 크기
        
    Returns:
        포맷된 크기 문자열
    """
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    size = float(size_bytes)
    
    while size >= 1024.0 and i < len(size_names) - 1:
        size /= 1024.0
        i += 1
    
    return f"{size:.1f} {size_names[i]}"
