"""
Integration Tests for Memory Tools Module

Tests memory reading command flow and hex dump formatting.
"""

import pytest
from unittest.mock import AsyncMock, patch
from embedded_debug_mcp.tools import memory_tools

@pytest.fixture
def mock_serial_manager():
    """Patch the serial_manager inside memory_tools."""
    with patch('embedded_debug_mcp.tools.memory_tools.serial_manager') as mock:
        yield mock

class TestFormatHexDump:
    """Test format_hex_dump helper function"""

    def test_format_hex_dump_basic(self):
        """
        GIVEN: Binary data
        WHEN: format_hex_dump called
        THEN: Returns properly formatted string
        """
        data = b'Hello'
        # format_hex_dump(data, base_address)
        result = memory_tools.format_hex_dump(data, 0x1000)
        
        # Expected format:
        # 00001000: 48 65 6c 6c 6f                                     |Hello|
        assert "00001000:" in result
        assert "48 65 6c 6c 6f" in result
        assert "|Hello|" in result

    def test_format_hex_dump_multiline(self):
        """
        GIVEN: Long binary data
        WHEN: format_hex_dump called
        THEN: Returns multiple lines
        """
        data = b'A' * 20
        result = memory_tools.format_hex_dump(data, 0)
        lines = result.strip().split('\n')
        assert len(lines) == 2

class TestReadMemoryHex:
    """Test read_memory_hex tool"""

    @pytest.mark.asyncio
    async def test_read_success(self, mock_serial_manager):
        """
        GIVEN: Serial manager sends command and receives data
        WHEN: read_memory_hex called
        THEN: Returns formatted hex dump
        """
        mock_serial_manager.send_command = AsyncMock(return_value=True)
        # Mock read_line to return something (though tool currently uses dummy data)
        # The tool says: "TODO: In production, parse actual device response... For now, simulate"
        # So mocks are just to ensure flow doesn't crash on send failure.
        mock_serial_manager.read_line = AsyncMock(return_value="OK")
        
        result = await memory_tools.read_memory_hex.fn(address="0x2000", size=16)
        
        assert result["success"] is True
        assert result["address"] == "0x2000"
        assert result["size"] == 16
        # Check mock usage
        mock_serial_manager.send_command.assert_called_with("read_memory 0x2000 16")

    @pytest.mark.asyncio
    async def test_invalid_address(self, mock_serial_manager):
        """
        GIVEN: Invalid hex address
        WHEN: read_memory_hex called
        THEN: Returns error
        """
        result = await memory_tools.read_memory_hex.fn(address="XYZ", size=16)
        
        assert result["success"] is False
        assert "Invalid address" in result["error"]

    @pytest.mark.asyncio
    async def test_invalid_size(self, mock_serial_manager):
        """
        GIVEN: Invalid size
        WHEN: read_memory_hex called
        THEN: Returns error
        """
        result = await memory_tools.read_memory_hex.fn(address="0x1000", size=0)
        assert result["success"] is False
        
        result = await memory_tools.read_memory_hex.fn(address="0x1000", size=5000)
        assert result["success"] is False

    @pytest.mark.asyncio
    async def test_connection_error(self, mock_serial_manager):
        """
        GIVEN: Connection fails
        WHEN: read_memory_hex called
        THEN: Returns error
        """
        mock_serial_manager.send_command = AsyncMock(return_value=False)
        
        result = await memory_tools.read_memory_hex.fn(address="0x1000", size=16)
        
        assert result["success"] is False
        assert "Device not connected" in result["error"]
