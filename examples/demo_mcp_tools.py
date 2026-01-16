#!/usr/bin/env python
"""
Demo MCP Tools - Test all serial tools without MCP client
Demonstrates the functionality of all available MCP tools
"""

import sys
import asyncio
from pathlib import Path

# Add src to Python path
project_root = Path(__file__).parent.resolve()
src_path = project_root / "src"
sys.path.insert(0, str(src_path))


async def demo_list_ports():
    """Demo: List serial ports tool"""
    print("\n" + "="*80)
    print("🔧 TOOL: list_serial_ports()")
    print("="*80)
    
    from embedded_debug_mcp.singleton import serial_manager
    
    try:
        ports = await serial_manager.list_ports()
        print(f"\n✅ Found {len(ports)} port(s):\n")
        for i, port in enumerate(ports, 1):
            print(f"{i}. Device: {port.device}")
            print(f"   Description: {port.description}")
            print(f"   Hardware ID: {port.hwid}\n")
    except Exception as e:
        print(f"\n❌ Error: {e}")


async def demo_device_status():
    """Demo: Get device status tool"""
    print("\n" + "="*80)
    print("🔧 TOOL: get_device_status()")
    print("="*80)
    
    from embedded_debug_mcp.singleton import serial_manager
    
    try:
        status = serial_manager.get_status()
        print(f"\n📊 Device Status:")
        print(f"   Connected: {status.connected}")
        print(f"   Port: {status.port or 'N/A'}")
        print(f"   Baudrate: {status.baudrate or 'N/A'}")
    except Exception as e:
        print(f"\n❌ Error: {e}")



async def demo_log_tools():
    """Demo: Log tools (without connection)"""
    print("\n" + "="*80)
    print("🔧 TOOL: get_recent_logs()")
    print("="*80)
    
    from embedded_debug_mcp.singleton import log_buffer
    
    try:
        logs = log_buffer.get_recent(count=10)
        print(f"\n📝 Recent Logs (showing {len(logs)} entries):")
        
        if logs:
            for log in logs[:5]:  # Show first 5
                print(f"   [{log.timestamp}] {log.level}: {log.message}")
        else:
            print("   (No logs available - device not connected)")
    except Exception as e:
        print(f"\n❌ Error: {e}")


async def demo_error_tools():
    """Demo: Get errors tool"""
    print("\n" + "="*80)
    print("🔧 TOOL: get_errors()")
    print("="*80)
    
    from embedded_debug_mcp.singleton import log_buffer
    
    try:
        errors = log_buffer.get_errors()
        print(f"\n⚠️  Error count: {len(errors)}")
        
        if errors:
            print(f"\nShowing first 3 errors:")
            for log in errors[:3]:
                print(f"   [{log.timestamp}] {log.errors}: {log.message}")
        else:
            print("   (No errors found)")
    except Exception as e:
        print(f"\n❌ Error: {e}")


async def demo_resources():
    """Demo: MCP Resources"""
    print("\n" + "="*80)
    print("📦 RESOURCES: Available MCP Resources")
    print("="*80)
    
    resources = [
        "device://status",
        "device://logs/recent",
        "device://logs/errors",
        "device://errors/registry"
    ]
    
    print("\n📋 Available resources:\n")
    for resource in resources:
        print(f"   • {resource}")
    
    print("\n💡 Resources can be read using: read_resource(uri)")


async def demo_prompts():
    """Demo: Available prompts"""
    print("\n" + "="*80)
    print("🤖 PROMPTS: AI Debugging Assistants")
    print("="*80)
    
    prompts = {
        "analyze_crash": "Analyze crash dumps and provide root cause",
        "explain_error": "Explain error codes with context",
        "suggest_fix": "Suggest fixes for detected issues",
        "debug_session": "Start guided debugging session"
    }
    
    print("\n🎯 Available prompts:\n")
    for name, desc in prompts.items():
        print(f"   • {name}: {desc}")


async def main():
    """Run all demos"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║        🚀 EMBEDDED DEBUG MCP SERVER - TOOLS DEMO                  ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    
    # Initialize the singleton globals before using tools
    from embedded_debug_mcp.singleton import init_globals
    init_globals(config_path="config/error_codes.yaml")
    
    try:
        # Demo all tools
        await demo_list_ports()
        await demo_device_status()
        await demo_log_tools()
        await demo_error_tools()
        await demo_resources()
        await demo_prompts()
        
        print("\n" + "="*80)
        print("✅ DEMO COMPLETE!")
        print("="*80)
        
        print("\n💡 Next steps:")
        print("   1. Restart Antigravity IDE to load MCP server")
        print("   2. Use natural language to call these tools:")
        print("      'Liệt kê COM ports bằng MCP server'")
        print("      'Kết nối COM10 với baudrate 115200'")
        print("      'Lấy 100 dòng log gần nhất'\n")
        
    except Exception as e:
        print(f"\n❌ Demo error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
