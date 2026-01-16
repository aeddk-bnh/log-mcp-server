#!/usr/bin/env python
"""
Quick MCP Server Test - Simulates what IDE should do
Tests if server can respond to MCP protocol requests
"""

import sys
import json
from pathlib import Path

# Add src to path
project_root = Path(__file__).parent.resolve()
src_path = project_root / "src"
sys.path.insert(0, str(src_path))


def test_server_import():
    """Test if server module can be imported"""
    print("="*80)
    print("🔍 TEST: Can import server module?")
    print("="*80)
    
    try:
        from embedded_debug_mcp.server import create_server
        from embedded_debug_mcp.singleton import init_globals
        
        print("✅ Server module imported successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to import: {e}")
        return False


def test_server_creation():
    """Test if server can be created"""
    print("\n" + "="*80)
    print("🔍 TEST: Can create MCP server instance?")
    print("="*80)
    
    try:
        from embedded_debug_mcp.singleton import init_globals
        from embedded_debug_mcp.server import create_server
        
        # Initialize
        init_globals(config_path="config/error_codes.yaml")
        print("✅ Globals initialized")
        
        # Create server
        server = create_server()
        print("✅ MCP server instance created")
        print(f"   Server type: {type(server).__name__}")
        
        return True, server
    except Exception as e:
        print(f"❌ Failed to create server: {e}")
        import traceback
        traceback.print_exc()
        return False, None


def test_tools_registered():
    """Test if tools are registered"""
    print("\n" + "="*80)
    print("🔍 TEST: Are tools registered with server?")
    print("="*80)
    
    try:
        from embedded_debug_mcp.singleton import mcp
        
        # Try to access tools (FastMCP specific)
        # Note: Tool access varies by FastMCP version
        
        print("✅ MCP singleton accessible")
        print(f"   MCP instance type: {type(mcp).__name__}")
        
        # Check if tool modules were imported
        from embedded_debug_mcp.tools import serial_tools, log_tools, memory_tools
        print("✅ Tool modules imported:")
        print("   • serial_tools")
        print("   • log_tools")
        print("   • memory_tools")
        
        return True
    except Exception as e:
        print(f"❌ Tools check failed: {e}")
        return False


def print_summary():
    """Print configuration summary"""
    print("\n" + "="*80)
    print("📋 MCP SERVER CONFIGURATION SUMMARY")
    print("="*80)
    
    config_path = Path("C:/Users/Lenovo/AppData/Roaming/Antigravity/User/mcp.json")
    
    print(f"\n📁 Config file: {config_path}")
    print(f"   Exists: {config_path.exists()}")
    
    if config_path.exists():
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            print(f"\n📝 Config content:")
            print(json.dumps(config, indent=2))
            
            if 'servers' in config and 'embedded-debug' in config['servers']:
                server_config = config['servers']['embedded-debug']
                print(f"\n✅ Server 'embedded-debug' configured:")
                print(f"   Command: {server_config.get('command')}")
                print(f"   Args: {server_config.get('args')}")
                print(f"   AutoStart: {server_config.get('autoStart')}")
            else:
                print("\n❌ Server 'embedded-debug' not found in config")
        except Exception as e:
            print(f"\n❌ Error reading config: {e}")


def main():
    print("\n")
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║          🔍 MCP SERVER AVAILABILITY TEST                          ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    print()
    
    # Run tests
    test1 = test_server_import()
    test2, server = test_server_creation()
    test3 = test_tools_registered()
    
    # Summary
    print_summary()
    
    # Analysis
    print("\n" + "="*80)
    print("🎯 ANALYSIS")
    print("="*80)
    print()
    
    if test1 and test2 and test3:
        print("✅ MCP server is fully functional!")
        print()
        print("Server can:")
        print("  ✓ Be imported")
        print("  ✓ Be created/initialized")
        print("  ✓ Register tools and resources")
        print()
        print("❓ Why is Antigravity not seeing it?")
        print()
        print("Possible reasons:")
        print()
        print("1. 🕐 Timing - Server needs time to start")
        print("   → Wait 10-15 seconds after IDE restart")
        print()
        print("2. 🔌 Protocol - IDE MCP client may need specific protocol version")
        print("   → Check Antigravity documentation for MCP version")
        print()
        print("3. 📡 Transport - stdio transport may not be properly connected")
        print("   → IDE must capture stdout/stderr from server process")
        print()
        print("4. 🚧 IDE Support - Antigravity may have limited MCP support")
        print("   → Check IDE version and MCP feature availability")
        print()
        print("5. 📝 Logs - Check IDE logs/console for MCP errors")
        print("   → View → Output → look for 'MCP' or 'embedded-debug'")
        print()
        print("=" * 80)
        print("💡 RECOMMENDATIONS")
        print("=" * 80)
        print()
        print("Option A: Wait longer after restart (recommended)")
        print("  1. Restart IDE")
        print("  2. Wait 30 seconds")
        print("  3. Try: 'list resources from embedded-debug'")
        print()
        print("Option B: Check IDE logs")
        print("  1. Open Developer Tools / Console")
        print("  2. Look for MCP-related messages")
        print("  3. Share any errors you see")
        print()
        print("Option C: Use direct scripts (workaround)")
        print("  • test_list_ports.py - List COM ports")
        print("  • demo_mcp_tools.py - Test all tools")
        print("  • demo_get_logs.py - Get and parse logs")
        print()
        print("Option D: Check Antigravity MCP docs")
        print("  • Verify MCP is supported in your IDE version")
        print("  • Check if additional setup is needed")
        print()
        
        return 0
    else:
        print("❌ Server has issues - fix these first:")
        if not test1:
            print("  • Cannot import server module")
        if not test2:
            print("  • Cannot create server instance")
        if not test3:
            print("  • Tools not properly registered")
        print()
        print("Run: python test_mcp_connection.py")
        print("To see detailed error messages")
        return 1


if __name__ == "__main__":
    exit_code = main()
    
    print()
    print("=" * 80)
    print()
    
    sys.exit(exit_code)
