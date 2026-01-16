"""
Serial Tools Module

This module implements MCP tools for serial communication.
"""

from ..singleton import mcp, serial_manager


@mcp.tool()
async def list_serial_ports() -> dict:
    """
    List available serial ports.
    
    Returns:
        Dict with success status and list of port information
    """
    try:
        ports = await serial_manager.list_ports()
        return {
            "success": True,
            "ports": [
                {
                    "device": port.device,
                    "description": port.description,
                    "hwid": port.hwid
                }
                for port in ports
            ]
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to list serial ports: {str(e)}"
        }


@mcp.tool()
async def connect_device(port: str, baudrate: int = 115200) -> dict:
    """
    Connect to embedded device via serial port.
    
    Args:
        port: Serial port device path (e.g., "COM3", "/dev/ttyUSB0")
        baudrate: Baud rate (default: 115200)
        
    Returns:
        Dict with connection status
    """
    try:
        success = await serial_manager.connect(port, baudrate)
        if success:
            return {
                "success": True,
                "message": f"Connected to {port} at {baudrate} baud"
            }
        else:
            return {
                "success": False,
                "error": f"Failed to connect to {port}"
            }
    except Exception as e:
        return {
            "success": False,
            "error": f"Connection error: {str(e)}"
        }


@mcp.tool()
async def disconnect_device() -> dict:
    """
    Disconnect from embedded device.
    
    Returns:
        Dict with disconnection status
    """
    try:
        success = await serial_manager.disconnect()
        if success:
            return {
                "success": True,
                "message": "Device disconnected"
            }
        else:
            return {
                "success": False,
                "error": "Failed to disconnect"
            }
    except Exception as e:
        return {
            "success": False,
            "error": f"Disconnection error: {str(e)}"
        }


@mcp.tool()
async def send_command(command: str) -> dict:
    """
    Send command to embedded device.
    
    Args:
        command: Command string to send
        
    Returns:
        Dict with send status
    """
    try:
        success = await serial_manager.send_command(command)
        if success:
            return {
                "success": True,
                "message": f"Command sent: {command}"
            }
        else:
            return {
                "success": False,
                "error": "Failed to send command - device not connected"
            }
    except Exception as e:
        return {
            "success": False,
            "error": f"Send command error: {str(e)}"
        }


@mcp.tool()
async def get_device_status() -> dict:
    """
    Get device connection status.
    
    Returns:
        Dict with connection status information
    """
    try:
        status = serial_manager.get_status()
        return {
            "success": True,
            "status": {
                "connected": status.connected,
                "port": status.port,
                "baudrate": status.baudrate
            }
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to get status: {str(e)}"
        }

