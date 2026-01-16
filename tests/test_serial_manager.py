"""
Unit Tests for Serial Manager Module

Tests serial port listing, connection management, and communication with mocked serial ports.
"""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch, call
from embedded_debug_mcp.serial_manager import SerialManager, PortInfo, ConnectionStatus


@pytest.fixture
def mock_serial_ports():
    """
    Create mock serial port list.
    
    Returns:
        list: Mock port objects
    """
    port1 = MagicMock()
    port1.device = "COM3"
    port1.description = "USB Serial Port"
    port1.hwid = "USB VID:PID=1234:5678"
    
    port2 = MagicMock()
    port2.device = "COM5"
    port2.description = "Bluetooth Serial"
    port2.hwid = "BTHENUM\\{00001101-0000-1000-8000-00805F9B34FB}"
    
    return [port1, port2]


@pytest.fixture
def manager():
    """
    Create SerialManager instance for testing.
    
    Returns:
        SerialManager: Fresh manager instance
    """
    return SerialManager()


class TestListPorts:
    """Test suite for list_ports() functionality"""
    
    @pytest.mark.asyncio
    async def test_list_ports(self, manager, mock_serial_ports):
        """
        GIVEN: System has available serial ports
        WHEN: list_ports() is called
        THEN: Returns list of PortInfo objects
        """
        with patch('serial.tools.list_ports.comports', return_value=mock_serial_ports):
            ports = await manager.list_ports()
            
            assert len(ports) == 2
            assert all(isinstance(p, PortInfo) for p in ports)
            assert ports[0].device == "COM3"
            assert ports[0].description == "USB Serial Port"
            assert ports[1].device == "COM5"
    
    @pytest.mark.asyncio
    async def test_list_ports_empty(self, manager):
        """
        GIVEN: No serial ports available
        WHEN: list_ports() is called
        THEN: Returns empty list
        """
        with patch('serial.tools.list_ports.comports', return_value=[]):
            ports = await manager.list_ports()
            
            assert isinstance(ports, list)
            assert len(ports) == 0
    
    @pytest.mark.asyncio
    async def test_list_ports_handles_none_description(self, manager):
        """
        GIVEN: Port with None description/hwid
        WHEN: list_ports() is called
        THEN: Converts None to empty string
        """
        mock_port = MagicMock()
        mock_port.device = "COM1"
        mock_port.description = None
        mock_port.hwid = None
        
        with patch('serial.tools.list_ports.comports', return_value=[mock_port]):
            ports = await manager.list_ports()
            
            assert ports[0].description == ""
            assert ports[0].hwid == ""


class TestConnect:
    """Test suite for connect() functionality"""
    
    @pytest.mark.asyncio
    async def test_connect_success(self, manager):
        """
        GIVEN: Valid serial port and baudrate
        WHEN: connect() is called
        THEN: Connection succeeds and returns True
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)) as mock_open:
            result = await manager.connect("COM3", 115200)
            
            assert result is True
            mock_open.assert_called_once_with(url="COM3", baudrate=115200)
            
            # Verify status
            status = manager.get_status()
            assert status.connected is True
            assert status.port == "COM3"
            assert status.baudrate == 115200
    
    @pytest.mark.asyncio
    async def test_connect_failure(self, manager):
        """
        GIVEN: Invalid port or connection error
        WHEN: connect() is called
        THEN: Returns False and status shows disconnected
        """
        with patch('serial_asyncio.open_serial_connection', 
                   side_effect=OSError("Port not found")):
            result = await manager.connect("COM99", 115200)
            
            assert result is False
            
            # Verify status shows disconnected
            status = manager.get_status()
            assert status.connected is False
            assert status.port is None
            assert status.baudrate is None
    
    @pytest.mark.asyncio
    async def test_connect_default_baudrate(self, manager):
        """
        GIVEN: No baudrate specified
        WHEN: connect() is called
        THEN: Uses default 115200 baudrate
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)) as mock_open:
            result = await manager.connect("COM3")
            
            assert result is True
            mock_open.assert_called_once_with(url="COM3", baudrate=115200)
    
    @pytest.mark.asyncio
    async def test_connect_custom_baudrate(self, manager):
        """
        GIVEN: Custom baudrate specified
        WHEN: connect() is called
        THEN: Uses specified baudrate
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)) as mock_open:
            result = await manager.connect("COM3", 9600)
            
            assert result is True
            mock_open.assert_called_once_with(url="COM3", baudrate=9600)
            
            status = manager.get_status()
            assert status.baudrate == 9600
    
    @pytest.mark.asyncio
    async def test_connect_closes_existing_connection(self, manager):
        """
        GIVEN: Manager already has an active connection
        WHEN: connect() is called again
        THEN: Old connection is closed first
        """
        mock_reader1 = AsyncMock()
        mock_writer1 = AsyncMock()
        mock_reader2 = AsyncMock()
        mock_writer2 = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   side_effect=[(mock_reader1, mock_writer1), (mock_reader2, mock_writer2)]):
            # First connection
            await manager.connect("COM3", 115200)
            
            # Second connection
            await manager.connect("COM5", 9600)
            
            # Verify first connection was closed
            mock_writer1.close.assert_called_once()
            mock_writer1.wait_closed.assert_called_once()


class TestDisconnect:
    """Test suite for disconnect() functionality"""
    
    @pytest.mark.asyncio
    async def test_disconnect(self, manager):
        """
        GIVEN: Active connection exists
        WHEN: disconnect() is called
        THEN: Connection is closed and returns True
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            result = await manager.disconnect()
            
            assert result is True
            mock_writer.close.assert_called_once()
            mock_writer.wait_closed.assert_called_once()
            
            # Verify status shows disconnected
            status = manager.get_status()
            assert status.connected is False
            assert status.port is None
    
    @pytest.mark.asyncio
    async def test_disconnect_not_connected(self, manager):
        """
        GIVEN: No active connection
        WHEN: disconnect() is called
        THEN: Returns True (idempotent)
        """
        result = await manager.disconnect()
        
        assert result is True
        status = manager.get_status()
        assert status.connected is False
    
    @pytest.mark.asyncio
    async def test_disconnect_handles_error(self, manager):
        """
        GIVEN: Active connection with wait_closed error
        WHEN: disconnect() is called
        THEN: State is reset and returns False
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        mock_writer.wait_closed.side_effect = Exception("Wait closed failed")
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            result = await manager.disconnect()
            
            # Should return False due to exception
            assert result is False
            
            # But state should still be reset
            status = manager.get_status()
            assert status.connected is False


class TestSendCommand:
    """Test suite for send_command() functionality"""
    
    @pytest.mark.asyncio
    async def test_send_command(self, manager):
        """
        GIVEN: Active connection
        WHEN: send_command() is called
        THEN: Command is sent and returns True
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            result = await manager.send_command("reset")
            
            assert result is True
            mock_writer.write.assert_called_once_with(b"reset\n")
            mock_writer.drain.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_send_command_adds_newline(self, manager):
        """
        GIVEN: Command without newline
        WHEN: send_command() is called
        THEN: Newline is added automatically
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            await manager.send_command("status")
            
            mock_writer.write.assert_called_once_with(b"status\n")
    
    @pytest.mark.asyncio
    async def test_send_command_preserves_existing_newline(self, manager):
        """
        GIVEN: Command already has newline
        WHEN: send_command() is called
        THEN: No additional newline is added
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            await manager.send_command("status\n")
            
            mock_writer.write.assert_called_once_with(b"status\n")
    
    @pytest.mark.asyncio
    async def test_send_command_not_connected(self, manager):
        """
        GIVEN: No active connection
        WHEN: send_command() is called
        THEN: Returns False without error
        """
        result = await manager.send_command("reset")
        
        assert result is False
    
    @pytest.mark.asyncio
    async def test_send_command_write_error(self, manager):
        """
        GIVEN: Write operation fails
        WHEN: send_command() is called
        THEN: Returns False
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        mock_writer.drain.side_effect = Exception("Drain failed")
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            result = await manager.send_command("reset")
            
            assert result is False


class TestReadLine:
    """Test suite for read_line() functionality"""
    
    @pytest.mark.asyncio
    async def test_read_line(self, manager):
        """
        GIVEN: Active connection with incoming data
        WHEN: read_line() is called
        THEN: Returns line without line endings
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        mock_reader.readline.return_value = b"INIT: System started\r\n"
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            line = await manager.read_line()
            
            assert line == "INIT: System started"
            mock_reader.readline.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_read_line_strips_endings(self, manager):
        """
        GIVEN: Data with various line endings
        WHEN: read_line() is called
        THEN: Line endings are stripped
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        test_cases = [
            (b"Test\r\n", "Test"),
            (b"Test\n", "Test"),
            (b"Test\r", "Test"),
            (b"Test", "Test"),
        ]
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            for input_data, expected in test_cases:
                mock_reader.readline.return_value = input_data
                line = await manager.read_line()
                assert line == expected
    
    @pytest.mark.asyncio
    async def test_read_line_not_connected(self, manager):
        """
        GIVEN: No active connection
        WHEN: read_line() is called
        THEN: Returns None
        """
        line = await manager.read_line()
        assert line is None
    
    @pytest.mark.asyncio
    async def test_read_line_no_data(self, manager):
        """
        GIVEN: readline() returns empty bytes
        WHEN: read_line() is called
        THEN: Returns None
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        mock_reader.readline.return_value = b""
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            line = await manager.read_line()
            assert line is None
    
    @pytest.mark.asyncio
    async def test_read_line_handles_decode_errors(self, manager):
        """
        GIVEN: Data with invalid UTF-8 bytes
        WHEN: read_line() is called
        THEN: Invalid bytes are replaced, no exception thrown
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        # Invalid UTF-8 sequence
        mock_reader.readline.return_value = b"Test\xFF\xFE\r\n"
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            line = await manager.read_line()
            
            # Should return string with replacement characters
            assert line is not None
            assert "Test" in line
    
    @pytest.mark.asyncio
    async def test_read_line_exception(self, manager):
        """
        GIVEN: readline() raises exception
        WHEN: read_line() is called
        THEN: Returns None
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        mock_reader.readline.side_effect = Exception("Read error")
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            
            line = await manager.read_line()
            assert line is None


class TestGetStatus:
    """Test suite for get_status() functionality"""
    
    @pytest.mark.asyncio
    async def test_get_status_disconnected(self, manager):
        """
        GIVEN: Manager is not connected
        WHEN: get_status() is called
        THEN: Returns disconnected status
        """
        status = manager.get_status()
        
        assert isinstance(status, ConnectionStatus)
        assert status.connected is False
        assert status.port is None
        assert status.baudrate is None
    
    @pytest.mark.asyncio
    async def test_get_status_connected(self, manager):
        """
        GIVEN: Manager is connected to port
        WHEN: get_status() is called
        THEN: Returns connected status with details
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 9600)
            
            status = manager.get_status()
            
            assert status.connected is True
            assert status.port == "COM3"
            assert status.baudrate == 9600
    
    @pytest.mark.asyncio
    async def test_get_status_after_disconnect(self, manager):
        """
        GIVEN: Manager was connected then disconnected
        WHEN: get_status() is called
        THEN: Returns disconnected status
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            await manager.connect("COM3", 115200)
            await manager.disconnect()
            
            status = manager.get_status()
            
            assert status.connected is False
            assert status.port is None


class TestIntegrationScenarios:
    """Test suite for complete usage scenarios"""
    
    @pytest.mark.asyncio
    async def test_full_connection_lifecycle(self, manager):
        """
        GIVEN: Fresh manager instance
        WHEN: Complete connect-send-read-disconnect cycle
        THEN: All operations succeed
        """
        mock_reader = AsyncMock()
        mock_writer = AsyncMock()
        mock_reader.readline.return_value = b"OK\r\n"
        
        with patch('serial_asyncio.open_serial_connection', 
                   return_value=(mock_reader, mock_writer)):
            # Connect
            connect_result = await manager.connect("COM3", 115200)
            assert connect_result is True
            
            # Send command
            send_result = await manager.send_command("ping")
            assert send_result is True
            
            # Read response
            line = await manager.read_line()
            assert line == "OK"
            
            # Disconnect
            disconnect_result = await manager.disconnect()
            assert disconnect_result is True
    
    @pytest.mark.asyncio
    async def test_reconnect_to_different_port(self, manager):
        """
        GIVEN: Connected to one port
        WHEN: Connect to different port
        THEN: First connection closed, new connection established
        """
        mock_reader1 = AsyncMock()
        mock_writer1 = AsyncMock()
        mock_reader2 = AsyncMock()
        mock_writer2 = AsyncMock()
        
        with patch('serial_asyncio.open_serial_connection', 
                   side_effect=[(mock_reader1, mock_writer1), (mock_reader2, mock_writer2)]):
            # Connect to COM3
            await manager.connect("COM3", 115200)
            status1 = manager.get_status()
            assert status1.port == "COM3"
            
            # Reconnect to COM5
            await manager.connect("COM5", 9600)
            status2 = manager.get_status()
            assert status2.port == "COM5"
            assert status2.baudrate == 9600
            
            # Verify first connection was closed
            mock_writer1.close.assert_called_once()
