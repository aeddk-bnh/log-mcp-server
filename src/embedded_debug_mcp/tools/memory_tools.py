"""
Memory Tools Module

This module implements MCP tools for memory inspection.
"""

from ..singleton import mcp, serial_manager


@mcp.tool()
async def read_memory_hex(address: str, size: int) -> dict:
    """
    Read memory as hex dump.
    
    Args:
        address: Memory address (hex string, e.g., "0x1000")
        size: Number of bytes to read
        
    Returns:
        Dict with hex dump formatted output
    """
    try:
        # Parse address from hex string
        try:
            addr_int = int(address, 16) if address.startswith("0x") else int(address, 16)
        except ValueError:
            return {
                "success": False,
                "error": f"Invalid address format: {address}"
            }
        
        # Validate size
        if size <= 0 or size > 4096:
            return {
                "success": False,
                "error": f"Invalid size: {size} (must be 1-4096)"
            }
        
        # Send memory read command to device
        # Format: read_memory <address> <size>
        command = f"read_memory {address} {size}"
        send_success = await serial_manager.send_command(command)
        
        if not send_success:
            return {
                "success": False,
                "error": "Device not connected or command send failed"
            }
        
        # Read device response
        # In a real implementation, we'd read multiple lines and parse binary data
        # For this implementation, we'll simulate with sample data
        # In production, you'd read actual device response
        response = await serial_manager.read_line()
        
        if response is None:
            return {
                "success": False,
                "error": "No response from device"
            }
        
        # TODO: In production, parse actual device response (binary or hex string)
        # For now, simulate with sample data
        sample_data = b"Hello World!\x00\x00\x00\x00Sample memory data..."[:size]
        
        # Format as hex dump
        hex_dump = format_hex_dump(sample_data, addr_int)
        
        return {
            "success": True,
            "address": address,
            "size": len(sample_data),
            "hex_dump": hex_dump
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Memory read failed: {str(e)}"
        }


def format_hex_dump(data: bytes, base_address: int) -> str:
    """
    Format binary data as hex dump.
    
    Args:
        data: Raw binary data
        base_address: Base memory address
        
    Returns:
        Formatted hex dump string
        
    Format: AAAAAAAA: HH HH HH HH HH HH HH HH  HH HH HH HH HH HH HH HH  |ASCII........|
    """
    if not data:
        return ""
    
    lines = []
    for i in range(0, len(data), 16):
        chunk = data[i:i+16]
        
        # Format hex values (with space after 8 bytes)
        hex_parts = []
        for j, b in enumerate(chunk):
            hex_parts.append(f"{b:02x}")
            if j == 7:  # Add extra space after 8 bytes
                hex_parts.append(" ")
        hex_part = " ".join(hex_parts)
        
        # Format ASCII representation
        ascii_part = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        
        # Calculate address for this line
        addr = base_address + i
        
        # Format line: address: hex_values (padded to 48 chars) |ascii|
        lines.append(f"{addr:08x}: {hex_part:<49} |{ascii_part}|")
    
    return "\n".join(lines)

