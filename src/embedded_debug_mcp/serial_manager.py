"""
Serial Manager Module

This module manages serial port connections and communication.
"""

import asyncio
import serial.tools.list_ports
import serial_asyncio
from dataclasses import dataclass
from typing import Optional


@dataclass
class PortInfo:
    """Serial port information"""
    device: str
    description: str
    hwid: str


@dataclass
class ConnectionStatus:
    """Connection status information"""
    connected: bool
    port: Optional[str]
    baudrate: Optional[int]


class SerialManager:
    """
    Manages serial port connections and communication.
    """
    
    def __init__(self):
        """
        Initialize serial manager.
        """
        self._reader: Optional[asyncio.StreamReader] = None
        self._writer: Optional[asyncio.StreamWriter] = None
        self._port: Optional[str] = None
        self._baudrate: Optional[int] = None
    
    async def list_ports(self) -> list[PortInfo]:
        """
        List available serial ports.
        
        Returns:
            List of PortInfo objects
        """
        ports = serial.tools.list_ports.comports()
        return [
            PortInfo(
                device=port.device,
                description=port.description or "",
                hwid=port.hwid or ""
            )
            for port in ports
        ]
    
    async def connect(self, port: str, baudrate: int = 115200) -> bool:
        """
        Connect to serial port.
        
        Args:
            port: Port device path (e.g., "COM3", "/dev/ttyUSB0")
            baudrate: Baud rate (default: 115200)
            
        Returns:
            True if connection successful, False otherwise
        """
        try:
            # Close existing connection if any
            if self._writer:
                await self.disconnect()
            
            # Open serial connection
            self._reader, self._writer = await serial_asyncio.open_serial_connection(
                url=port,
                baudrate=baudrate
            )
            self._port = port
            self._baudrate = baudrate
            return True
        except (serial.SerialException, OSError) as e:
            # Connection failed
            import logging
            logging.getLogger(__name__).error(f"Connection to {port} failed: {e}")
            self._reader = None
            self._writer = None
            self._port = None
            self._baudrate = None
            return False
    
    async def disconnect(self) -> bool:
        """
        Disconnect from serial port.
        
        Returns:
            True if disconnection successful, False otherwise
        """
        try:
            if self._writer:
                self._writer.close()
                await self._writer.wait_closed()
            
            self._reader = None
            self._writer = None
            self._port = None
            self._baudrate = None
            return True
        except Exception:
            # Disconnection failed, but still reset state
            self._reader = None
            self._writer = None
            self._port = None
            self._baudrate = None
            return False
    
    async def send_command(self, command: str) -> bool:
        """
        Send command to device.
        
        Args:
            command: Command string to send
            
        Returns:
            True if send successful, False otherwise
        """
        if not self._writer:
            return False
        
        try:
            # Add newline if not present
            if not command.endswith('\n'):
                command += '\n'
            
            self._writer.write(command.encode('utf-8'))
            await self._writer.drain()
            return True
        except Exception:
            return False
    
    async def read_line(self) -> Optional[str]:
        """
        Read single line asynchronously.
        
        Returns:
            Line string or None if no data or error
        """
        if not self._reader:
            return None
        
        try:
            line = await self._reader.readline()
            if line:
                # Debug logging: print raw bytes
                import logging
                logging.getLogger(__name__).debug(f"RAW READ: {line}")
                
                decoded = line.decode('utf-8', errors='replace').rstrip('\r\n')
                logging.getLogger(__name__).debug(f"DECODED: {decoded}")
                return decoded
            return None
        except Exception as e:
            import logging
            import asyncio
            # Force disconnect on error to prevent spam
            logging.getLogger(__name__).error(f"CRITICAL READ ERROR: {e} -> INITIATING DISCONNECT")
            await self.disconnect()
            await asyncio.sleep(1.0) # Debounce
            return None
    
    def get_status(self) -> ConnectionStatus:
        """
        Get current connection status.
        
        Returns:
            ConnectionStatus object
        """
        return ConnectionStatus(
            connected=self._writer is not None,
            port=self._port,
            baudrate=self._baudrate
        )

