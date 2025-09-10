#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Configuration settings for Audion Parallel Processor
"""

from typing import Optional
from pydantic import BaseModel, Field


# Default configuration
PRODUCTION_URL = "http://localhost:59005"  # 기본값만 설정, 하드코딩 제거
TIMEOUT = 30.0
MAX_CONCURRENT = 5
MAX_WORKERS = 5
BATCH_SIZE = 10
DELAY_BETWEEN_BATCHES = 1.0


class AudionConfig(BaseModel):
    """Audion API 설정을 위한 기본 클래스"""
    
    api_key: str = Field(..., description="Audion API 키")
    base_url: str = Field(default=PRODUCTION_URL, description="API 서버 베이스 URL")
    timeout: float = Field(default=TIMEOUT, description="요청 타임아웃 (초)")
    
    class Config:
        """Pydantic 설정"""
        validate_assignment = True
        extra = "forbid"


class ParallelConfig(AudionConfig):
    """병렬 처리 관련 설정"""
    
    max_concurrent: int = Field(default=MAX_CONCURRENT, description="최대 동시 요청 수")
    max_workers: int = Field(default=MAX_WORKERS, description="최대 워커 스레드 수")
    batch_size: int = Field(default=BATCH_SIZE, description="배치 크기")
    delay_between_batches: float = Field(default=DELAY_BETWEEN_BATCHES, description="배치 간 지연 시간 (초)")
    
    class Config:
        """Pydantic 설정"""
        validate_assignment = True
        extra = "forbid"
