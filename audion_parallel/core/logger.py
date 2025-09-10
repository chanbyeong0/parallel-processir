#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Logging utilities for Audion Parallel Processor
"""

import logging
import sys
from typing import Optional

try:
    from loguru import logger as loguru_logger
    HAS_LOGURU = True
except ImportError:
    HAS_LOGURU = False
    loguru_logger = None


def get_logger(name: str, level: str = "INFO") -> logging.Logger:
    """
    로거 인스턴스를 반환합니다.
    
    Args:
        name: 로거 이름
        level: 로그 레벨 (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    
    Returns:
        로거 인스턴스
    """
    if HAS_LOGURU:
        # loguru가 설치되어 있으면 사용
        return _get_loguru_logger(name, level)
    else:
        # 기본 logging 모듈 사용
        return _get_standard_logger(name, level)


def _get_loguru_logger(name: str, level: str = "INFO"):
    """loguru 로거 설정"""
    # loguru는 전역 설정을 사용하므로 이름 기반 로거 반환
    class LoguruAdapter:
        def __init__(self, logger_name: str):
            self.name = logger_name
            
        def info(self, msg, *args, **kwargs):
            loguru_logger.info(f"[{self.name}] {msg}", *args, **kwargs)
            
        def debug(self, msg, *args, **kwargs):
            loguru_logger.debug(f"[{self.name}] {msg}", *args, **kwargs)
            
        def warning(self, msg, *args, **kwargs):
            loguru_logger.warning(f"[{self.name}] {msg}", *args, **kwargs)
            
        def error(self, msg, *args, **kwargs):
            loguru_logger.error(f"[{self.name}] {msg}", *args, **kwargs)
            
        def critical(self, msg, *args, **kwargs):
            loguru_logger.critical(f"[{self.name}] {msg}", *args, **kwargs)
    
    return LoguruAdapter(name)


def _get_standard_logger(name: str, level: str = "INFO") -> logging.Logger:
    """표준 logging 모듈 로거 설정"""
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        # 핸들러가 없으면 새로 설정
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    
    logger.setLevel(getattr(logging, level.upper()))
    return logger


def configure_logging(
    level: str = "INFO",
    format_string: Optional[str] = None,
    use_loguru: bool = True
) -> None:
    """
    전역 로깅 설정
    
    Args:
        level: 로그 레벨
        format_string: 포맷 문자열
        use_loguru: loguru 사용 여부
    """
    if use_loguru and HAS_LOGURU:
        # loguru 설정
        loguru_logger.remove()  # 기본 핸들러 제거
        
        format_str = format_string or (
            "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
            "<level>{message}</level>"
        )
        
        loguru_logger.add(
            sys.stdout,
            format=format_str,
            level=level.upper(),
            colorize=True
        )
    else:
        # 표준 logging 설정
        logging.basicConfig(
            level=getattr(logging, level.upper()),
            format=format_string or '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            stream=sys.stdout
        )
