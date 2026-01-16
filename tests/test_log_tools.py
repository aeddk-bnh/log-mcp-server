"""
Integration Tests for Log Tools Module

Tests log retrieval, search, and buffer management tools.
Mocks singleton.log_buffer to verify tool logic and response formatting.
"""

import pytest
from unittest.mock import MagicMock, patch
from embedded_debug_mcp.tools import log_tools
from embedded_debug_mcp.log_buffer import LogEntry

@pytest.fixture
def mock_log_buffer():
    """Patch the global log buffer."""
    with patch('embedded_debug_mcp.singleton.log_buffer') as mock:
        yield mock

class TestGetRecentLogs:
    """Test get_recent_logs tool"""

    @pytest.mark.asyncio
    async def test_get_simple(self, mock_log_buffer):
        """
        GIVEN: Log buffer returns entries
        WHEN: get_recent_logs called
        THEN: Returns formatted logs
        """
        entry = LogEntry("2024-01-01", "TAG", "info", "Msg", "Raw", [])
        mock_log_buffer.get_recent.return_value = [entry]
        
        result = await log_tools.get_recent_logs.fn(count=5)
        
        if not result["success"]:
            pytest.fail(f"Tool failed: {result.get('error')}")

        assert result["success"] is True
        assert result["count"] == 1
        assert result["logs"][0]["message"] == "Msg"
        mock_log_buffer.get_recent.assert_called_with(5, None)

    @pytest.mark.asyncio
    async def test_filter_level_logic(self, mock_log_buffer):
        """
        GIVEN: Filter 'level:error'
        WHEN: get_recent_logs called
        THEN: Passes correct lambda to buffer
        """
        # Setup mock to capture arguments
        mock_log_buffer.get_recent.return_value = []
        
        await log_tools.get_recent_logs.fn(count=10, filter="level:error")
        
        # Verify call args
        call = mock_log_buffer.get_recent.call_args
        # Could be positional or kwargs
        args = call.args
        kwargs = call.kwargs
        
        if args:
            count_arg = args[0]
            filter_arg = args[1]
        else:
            count_arg = kwargs.get('count', 100) # Default from tool param? No, passed value
            # Actually tool passes it as: log_buffer.get_recent(count, filter_fn)
            # So it MUST be positional in the code I saw.
            pass
            
        # Code in log_tools.py: logs = singleton.log_buffer.get_recent(count, filter_fn)
        # So it is purely positional.
        
        count_arg = args[0]
        filter_arg = args[1]
        
        # Test the captured lambda
        assert count_arg == 10
        assert callable(filter_arg)
        
        # Verify lambda behavior
        e1 = LogEntry("", "", "error", "", "", [])
        e2 = LogEntry("", "", "info", "", "", [])
        assert filter_arg(e1) is True
        assert filter_arg(e2) is False

    @pytest.mark.asyncio
    async def test_filter_tag_logic(self, mock_log_buffer):
        """
        GIVEN: Filter 'tag:PAYMENT'
        WHEN: get_recent_logs called
        THEN: Passes correct lambda
        """
        mock_log_buffer.get_recent.return_value = []
        await log_tools.get_recent_logs.fn(filter="tag:PAYMENT")
        
        args = mock_log_buffer.get_recent.call_args.args
        filter_arg = args[1]
        
        e1 = LogEntry("", "PAYMENT", "", "", "", [])
        e2 = LogEntry("", "SYSTEM", "", "", "", [])
        assert filter_arg(e1) is True
        assert filter_arg(e2) is False

class TestSearchLogs:
    """Test search_logs tool"""

    @pytest.mark.asyncio
    async def test_search_success(self, mock_log_buffer):
        """
        GIVEN: Search returns results
        WHEN: search_logs called
        THEN: Returns results
        """
        entry = LogEntry("", "", "", "Found it", "", [])
        mock_log_buffer.search.return_value = [entry]
        
        result = await log_tools.search_logs.fn(query="Found", regex=True)
        
        if not result["success"]:
            pytest.fail(f"Tool failed: {result.get('error')}")
            
        assert result["success"] is True
        assert result["count"] == 1
        mock_log_buffer.search.assert_called_with("Found", True)

class TestGetErrors:
    """Test get_errors tool"""

    @pytest.mark.asyncio
    async def test_get_errors_logic(self, mock_log_buffer):
        """
        GIVEN: Tool called
        WHEN: get_errors
        THEN: Filters for entries with errors
        """
        mock_log_buffer.get_recent.return_value = []
        
        await log_tools.get_errors.fn()
        
        # get_errors uses kwargs: get_recent(count=10000, filter_fn=...)
        call = mock_log_buffer.get_recent.call_args
        kwargs = call.kwargs
        filter_arg = kwargs['filter_fn']
        
        e1 = LogEntry("", "", "", "", "", ["E01"])
        e2 = LogEntry("", "", "", "", "", [])
        
        assert filter_arg(e1) is True
        assert filter_arg(e2) is False

class TestClearBuffer:
    """Test clear_log_buffer tool"""

    @pytest.mark.asyncio
    async def test_clear(self, mock_log_buffer):
        """
        GIVEN: Tool called
        WHEN: clear_log_buffer
        THEN: Calls clear on buffer
        """
        await log_tools.clear_log_buffer.fn()
        mock_log_buffer.clear.assert_called_once()
