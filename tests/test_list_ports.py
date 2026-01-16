#!/usr/bin/env python
"""
Quick test script to list COM ports using the MCP server's serial manager
"""

import sys
import asyncio
from pathlib import Path

# Add src to Python path
project_root = Path(__file__).parent.resolve()
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

async def main():
    """Test list_serial_ports functionality"""
    from embedded_debug_mcp.serial_manager import SerialManager
    
    # Create serial manager instance
    serial_mgr = SerialManager()
    
    # List available ports
    print("🔍 Scanning for available COM ports...\n")
    ports = await serial_mgr.list_ports()
    
    if not ports:
        print("❌ No COM ports found!")
        return
    
    print(f"✅ Found {len(ports)} COM port(s):\n")
    print("-" * 80)
    
    for i, port in enumerate(ports, 1):
        print(f"\n{i}. Port: {port.device}")
        print(f"   Description: {port.description}")
        print(f"   Hardware ID: {port.hwid}")
        print(f"   Manufacturer: {port.manufacturer if hasattr(port, 'manufacturer') else 'N/A'}")
    
    print("\n" + "-" * 80)

if __name__ == "__main__":
    asyncio.run(main())
