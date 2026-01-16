"""
Integration Tests for Serial Tools Module

Tests the serial tools by mocking the underlying SerialManager.
Uses .fn to call FastMCP tools directly.
"""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from embedded_debug_mcp.tools import serial_tools
from embedded_debug_mcp.serial_manager import PortInfo, ConnectionStatus

@pytest.fixture
def mock_serial_manager():
    """Patch the serial_manager used by serial_tools."""
    with patch('embedded_debug_mcp.tools.serial_tools.serial_manager') as mock:
        yield mock

class TestListSerialPorts:
    """Test list_serial_ports tool"""
    
    @pytest.mark.asyncio
    async def test_list_serial_ports_success(self, mock_serial_manager):
        """
        GIVEN: Serial manager returns a list of ports
        WHEN: list_serial_ports is called
        THEN: Returns success dict with port info
        """
        # Mock return value
        port = PortInfo("COM3", "USB Serial", "VID:PID")
        mock_serial_manager.list_ports = AsyncMock(return_value=[port])
        
        # Call tool
        result = await serial_tools.list_serial_ports.fn()
        
        assert result["success"] is True
        assert len(result["ports"]) == 1
        assert result["ports"][0]["device"] == "COM3"
        assert result["ports"][0]["description"] == "USB Serial"

    @pytest.mark.asyncio
    async def test_list_serial_ports_error(self, mock_serial_manager):
        """
        GIVEN: Serial manager raises exception
        WHEN: list_serial_ports is called
        THEN: Returns failure dict
        """
        mock_serial_manager.list_ports = AsyncMock(side_effect=Exception("Driver Error"))
        
        result = await serial_tools.list_serial_ports.fn()
        
        assert result["success"] is False
        assert "Driver Error" in result["error"]

class TestConnectDevice:
    """Test connect_device tool"""
    
    @pytest.mark.asyncio
    async def test_connect_success(self, mock_serial_manager):
        """
        GIVEN: Connect succeeds
        WHEN: connect_device called
        THEN: Returns success
        """
        mock_serial_manager.connect = AsyncMock(return_value=True)
        
        result = await serial_tools.connect_device.fn(port="COM3")
        
        assert result["success"] is True
        assert "Connected to COM3" in result["message"]
        mock_serial_manager.connect.assert_called_with("COM3", 115200)

    @pytest.mark.asyncio
    async def test_connect_failure(self, mock_serial_manager):
        """
        GIVEN: Connect fails
        WHEN: connect_device called
        THEN: Returns failure
        """
        mock_serial_manager.connect = AsyncMock(return_value=False)
        
        result = await serial_tools.connect_device.fn(port="COM3")
        
        assert result["success"] is False
        assert "Failed to connect" in result["error"]

class TestSendCommand:
    """Test send_command tool"""
    
    @pytest.mark.asyncio
    async def test_send_command_success(self, mock_serial_manager):
        """
        GIVEN: Command sent
        WHEN: send_command called
        THEN: Returns success
        """
        mock_serial_manager.send_command = AsyncMock(return_value=True)
        
        result = await serial_tools.send_command.fn(command="RESET")
        
        assert result["success"] is True
        assert "Command sent" in result["message"]
        mock_serial_manager.send_command.assert_called_with("RESET")

class TestDeviceStatus:
    """Test get_device_status tool"""
    
    @pytest.mark.asyncio
    async def test_get_status(self, mock_serial_manager):
        """
        GIVEN: Manager returns status
        WHEN: get_device_status called
        THEN: Returns status dict
        """
        status = ConnectionStatus(True, "COM3", 9600)
        mock_serial_manager.get_status.return_value = status
        
        result = await serial_tools.get_device_status.fn()
        
        assert result["success"] is True
        assert result["status"]["connected"] is True
        assert result["status"]["port"] == "COM3"
