#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Audion Parallel Processor

Audion API를 위한 고성능 병렬 처리 라이브러리
"""

__version__ = "1.0.0"
__author__ = "MAGO"
__email__ = "contact@mago.ai"

from .core.config import AudionConfig
from .core.simple_processor import process_tasks_and_save, Task

__all__ = [
    "AudionConfig",
    "process_tasks_and_save",
    "Task",
]
