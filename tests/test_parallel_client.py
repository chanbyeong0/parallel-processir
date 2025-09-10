#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Tests for ParallelAudionClient
"""

import pytest
from unittest.mock import Mock, patch
from audion_parallel.clients.parallel_client import ParallelAudionClient


def test_client_initialization():
    """클라이언트 초기화 테스트"""
    client = ParallelAudionClient(
        api_key="test-key",
        max_workers=3
    )
    
    assert client.config.api_key == "test-key"
    assert client.max_workers == 3


def test_process_parallel_empty_tasks():
    """빈 작업 목록 처리 테스트"""
    client = ParallelAudionClient(api_key="test-key")
    results = client.process_parallel([])
    
    assert results == []


@patch('audion_parallel.clients.parallel_client.requests.post')
def test_flow_success(mock_post):
    """성공적인 flow 처리 테스트"""
    # Mock response 설정
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"result": "success"}
    mock_post.return_value = mock_response
    
    client = ParallelAudionClient(api_key="test-key")
    
    result = client.flow(
        flow="test_flow",
        input_type="url",
        input="https://example.com/test.mp3"
    )
    
    assert result["status"] == "success"
    assert result["input"] == "https://example.com/test.mp3"
    assert "processing_time" in result


@patch('audion_parallel.clients.parallel_client.requests.post')
def test_flow_error(mock_post):
    """flow 처리 오류 테스트"""
    # Mock이 예외를 발생시키도록 설정
    mock_post.side_effect = Exception("Connection error")
    
    client = ParallelAudionClient(api_key="test-key")
    
    result = client.flow(
        flow="test_flow",
        input_type="url", 
        input="https://example.com/test.mp3"
    )
    
    assert result["status"] == "error"
    assert "Connection error" in result["error"]


if __name__ == "__main__":
    pytest.main([__file__])
