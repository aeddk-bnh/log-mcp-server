"""
Integration Tests for Device Resources Module

Tests MCP resource endpoints by mocking underlying services.
"""

import pytest
import json
from unittest.mock import MagicMock, patch
from embedded_debug_mcp.resources import device_resources
from embedded_debug_mcp.serial_manager import ConnectionStatus
from embedded_debug_mcp.log_buffer import LogEntry
from embedded_debug_mcp.error_registry import ErrorInfo

@pytest.fixture
def mock_singletons():
    """Patch all singletons used by resources."""
    with patch('embedded_debug_mcp.singleton.serial_manager') as sm, \
         patch('embedded_debug_mcp.singleton.log_buffer') as lb, \
         patch('embedded_debug_mcp.singleton.error_registry') as er:
        yield sm, lb, er

class TestDeviceStatusResource:
    """Test device://status"""

    @pytest.mark.asyncio
    async def test_get_status(self, mock_singletons):
        sm, _, _ = mock_singletons
        status = ConnectionStatus(True, "COM1", 9600)
        sm.get_status.return_value = status
        
        # Access underlying function if wrapped, or call directly
        func = getattr(device_resources.get_device_status_resource, 'fn', device_resources.get_device_status_resource)
        result = await func()
        
        data = json.loads(result)
        if "error" in data:
            pytest.fail(f"Resource returned error: {data['error']}")
            
        assert data["connected"] is True
        assert data["port"] == "COM1"

class TestRecentLogsResource:
    """Test device://logs/recent"""

    @pytest.mark.asyncio
    async def test_get_logs(self, mock_singletons):
        _, lb, _ = mock_singletons
        entry = LogEntry("2024", "TAG", "info", "Msg", "", [])
        lb.get_recent.return_value = [entry]
        
        func = getattr(device_resources.get_recent_logs_resource, 'fn', device_resources.get_recent_logs_resource)
        result = await func()
        
        data = json.loads(result)
        if "error" in data:
            pytest.fail(f"Resource returned error: {data['error']}")
            
        assert data["count"] == 1
        assert data["logs"][0]["message"] == "Msg"

class TestErrorLogsResource:
    """Test device://logs/errors"""

    @pytest.mark.asyncio
    async def test_get_errors(self, mock_singletons):
        _, lb, _ = mock_singletons
        lb.get_recent.return_value = []
        
        func = getattr(device_resources.get_error_logs_resource, 'fn', device_resources.get_error_logs_resource)
        result = await func()
        
        # Verify result first
        data = json.loads(result)
        if "error" in data:
            pytest.fail(f"Resource returned error: {data['error']}")
        
        # Verify filter lambda was passed
        # Check if called (might not be if error occurred)
        lb.get_recent.assert_called()
        
        kwargs = lb.get_recent.call_args.kwargs
        filter_fn = kwargs.get('filter_fn')
        
        e1 = LogEntry("", "", "", "", "", ["E1"])
        e2 = LogEntry("", "", "", "", "", [])
        assert filter_fn(e1) is True
        assert filter_fn(e2) is False

class TestErrorRegistryResource:
    """Test device://errors/registry"""

    @pytest.mark.asyncio
    async def test_get_registry(self, mock_singletons):
        _, _, er = mock_singletons
        # Fix: Remove extra argument from ErrorInfo
        info = ErrorInfo("E1", "Desc", "HW", "High")
        er.get_all.return_value = {"E1": info}
        
        func = getattr(device_resources.get_error_registry_resource, 'fn', device_resources.get_error_registry_resource)
        result = await func()
        
        data = json.loads(result)
        if "error" in data:
            pytest.fail(f"Resource returned error: {data['error']}")
            
        assert data["count"] == 1
        assert data["errors"]["E1"]["description"] == "Desc"
