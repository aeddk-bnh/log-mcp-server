"""
Integration Tests for Debug Prompts Module

Tests prompt generation using mocked ErrorRegistry.
"""

import pytest
from unittest.mock import MagicMock, patch
from embedded_debug_mcp.prompts import debug_prompts
from embedded_debug_mcp.error_registry import ErrorInfo

@pytest.fixture
def mock_singletons():
    with patch('embedded_debug_mcp.singleton.error_registry') as er, \
         patch('embedded_debug_mcp.singleton.mcp'): # mcp prompt decorator might be used at import time
        yield er

class TestAnalyzeCrash:
    """Test analyze_crash prompt"""
    
    @pytest.mark.asyncio
    async def test_prompt_content(self):
        func = getattr(debug_prompts.analyze_crash, 'fn', debug_prompts.analyze_crash)
        result = await func(logs="Crash detected", context="During boot")
        
        assert "Crash Analysis Request" in result
        assert "Crash detected" in result
        assert "During boot" in result

class TestExplainError:
    """Test explain_error prompt"""
    
    @pytest.mark.asyncio
    async def test_known_error(self, mock_singletons):
        er = mock_singletons
        info = ErrorInfo("E1", "Desc", "HW", "High")
        er.get_error.return_value = info
        
        func = getattr(debug_prompts.explain_error, 'fn', debug_prompts.explain_error)
        result = await func(error_code="E1")
        
        assert "Error Code Explanation: E1" in result
        assert "Hardware Error" in result
        assert "Desc" in result

    @pytest.mark.asyncio
    async def test_unknown_error(self, mock_singletons):
        er = mock_singletons
        er.get_error.return_value = None
        
        func = getattr(debug_prompts.explain_error, 'fn', debug_prompts.explain_error)
        result = await func(error_code="E_UNKNOWN")
        
        assert "Unknown Error Code" in result
        assert "E_UNKNOWN" in result

class TestSuggestFix:
    """Test suggest_fix prompt"""
    
    @pytest.mark.asyncio
    async def test_fix_content(self, mock_singletons):
        er = mock_singletons
        info = ErrorInfo("E1", "Desc", "HW", "High")
        er.get_error.return_value = info
        
        func = getattr(debug_prompts.suggest_fix, 'fn', debug_prompts.suggest_fix)
        result = await func(error_code="E1", logs="Log context")
        
        assert "Fix Suggestion Request" in result
        assert "E1" in result
        assert "Log context" in result

class TestDebugSession:
    """Test debug_session prompt"""
    
    @pytest.mark.asyncio
    async def test_session_content(self):
        func = getattr(debug_prompts.debug_session, 'fn', debug_prompts.debug_session)
        result = await func(issue_description="Screen frozen")
        
        assert "Guided Debug Session" in result
        assert "Screen frozen" in result
        assert "Step 1: Information Gathering" in result
