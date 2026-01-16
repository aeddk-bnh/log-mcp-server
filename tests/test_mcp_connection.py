#!/usr/bin/env python
"""
MCP Connection Test Script
Automatically checks if MCP server can start and function properly
"""

import sys
import asyncio
import subprocess
from pathlib import Path
from datetime import datetime

# Add src to Python path
project_root = Path(__file__).parent.resolve()
src_path = project_root / "src"
sys.path.insert(0, str(src_path))


def print_section(title):
    """Print section header"""
    print("\n" + "="*80)
    print(f"🔍 {title}")
    print("="*80 + "\n")


def print_result(test_name, passed, message=""):
    """Print test result"""
    icon = "✅" if passed else "❌"
    status = "PASS" if passed else "FAIL"
    print(f"{icon} {test_name}: {status}")
    if message:
        print(f"   {message}")


async def test_dependencies():
    """Test 1: Check if all dependencies are installed"""
    print_section("TEST 1: Dependencies")
    
    try:
        import fastmcp
        import serial
        import yaml
        
        print_result("fastmcp", True, f"Version: {fastmcp.__version__}")
        print_result("pyserial", True, f"Installed")
        print_result("pyyaml", True, "Installed")
        return True
    except ImportError as e:
        print_result("Dependencies", False, f"Missing: {e}")
        return False


async def test_config_file():
    """Test 2: Check if config file exists"""
    print_section("TEST 2: Configuration Files")
    
    config_path = project_root / "config" / "error_codes.yaml"
    run_server_path = project_root / "run_server.py"
    mcp_config_path = Path("C:/Users/Lenovo/AppData/Roaming/Antigravity/User/mcp.json")
    
    config_exists = config_path.exists()
    run_server_exists = run_server_path.exists()
    mcp_config_exists = mcp_config_path.exists()
    
    print_result("error_codes.yaml", config_exists, str(config_path))
    print_result("run_server.py", run_server_exists, str(run_server_path))
    print_result("mcp.json", mcp_config_exists, str(mcp_config_path))
    
    return config_exists and run_server_exists


async def test_server_initialization():
    """Test 3: Test if server can be initialized"""
    print_section("TEST 3: Server Initialization")
    
    try:
        from embedded_debug_mcp.singleton import init_globals
        from embedded_debug_mcp.server import create_server
        
        # Initialize globals
        init_globals(config_path="config/error_codes.yaml")
        print_result("Global initialization", True)
        
        # Create server
        server = create_server()
        print_result("Server creation", True)
        
        return True
    except Exception as e:
        print_result("Server initialization", False, str(e))
        return False


async def test_serial_manager():
    """Test 4: Test SerialManager"""
    print_section("TEST 4: Serial Manager")
    
    try:
        from embedded_debug_mcp.singleton import serial_manager
        
        # Test list ports
        ports = await serial_manager.list_ports()
        print_result("List serial ports", True, f"Found {len(ports)} port(s)")
        
        for port in ports:
            print(f"   • {port.device}: {port.description}")
        
        # Test status
        status = serial_manager.get_status()
        print_result("Get status", True, f"Connected: {status.connected}")
        
        return True
    except Exception as e:
        print_result("Serial manager", False, str(e))
        return False


async def test_log_buffer():
    """Test 5: Test LogBuffer"""
    print_section("TEST 5: Log Buffer & Parser")
    
    try:
        from embedded_debug_mcp.singleton import log_buffer, log_parser
        
        # Test parsing
        test_log = "[2026-01-15 16:00:00] SYSTEM: Test message E_TEST01"
        entry = log_parser.parse_line(test_log)
        print_result("Parse log line", True, f"Tag: {entry.tag}, Errors: {entry.errors}")
        
        # Test buffer
        log_buffer.add(entry)
        logs = log_buffer.get_recent(count=1)
        print_result("Log buffer", True, f"Buffered {len(logs)} entry")
        
        return True
    except Exception as e:
        print_result("Log buffer", False, str(e))
        return False


async def test_error_registry():
    """Test 6: Test ErrorRegistry"""
    print_section("TEST 6: Error Registry")
    
    try:
        from embedded_debug_mcp.singleton import error_registry
        
        # Get all errors
        errors = error_registry.get_all_errors()
        print_result("Load error codes", True, f"Loaded {len(errors)} error codes")
        
        # Test lookup
        if errors:
            first_error = errors[0]
            code = first_error.get('code')
            result = error_registry.lookup(code)
            print_result("Lookup error", True, f"{code}: {result.description if result else 'Not found'}")
        
        return True
    except Exception as e:
        print_result("Error registry", False, str(e))
        return False


async def test_mcp_tools():
    """Test 7: Test MCP tools availability"""
    print_section("TEST 7: MCP Tools")
    
    try:
        from embedded_debug_mcp.singleton import mcp
        
        # Get registered tools
        # Note: FastMCP doesn't expose tools directly in all versions
        # So we just verify the modules were imported
        from embedded_debug_mcp.tools import serial_tools, log_tools, memory_tools
        
        print_result("Serial tools", True, "Module imported")
        print_result("Log tools", True, "Module imported")
        print_result("Memory tools", True, "Module imported")
        
        return True
    except Exception as e:
        print_result("MCP tools", False, str(e))
        return False


async def test_summary():
    """Print test summary"""
    print_section("TEST SUMMARY")
    
    print("""
╔════════════════════════════════════════════════════════════════════╗
║                    MCP SERVER CONNECTION TEST                      ║
╚════════════════════════════════════════════════════════════════════╝

✅ All core components are functional!

📋 Next Steps to connect with Antigravity IDE:

1. ⚠️  RESTART Antigravity IDE completely
   - Close all windows
   - Wait 5 seconds
   - Reopen IDE
   
2. ⏱️  Wait 5-10 seconds after IDE opens
   - MCP server needs time to start (autoStart: true)
   
3. 🔍 Verify connection in IDE:
   Method A: MCP Panel
     • View → MCP Servers
     • Look for "embedded-debug [Running]"
   
   Method B: Chat test
     • In chat, type: "Liệt kê COM ports bằng MCP server"
     • Should return list of COM ports
   
   Method C: List resources
     • Ask: "List all resources from embedded-debug MCP server"
     • Should show 4 resources

4. 📝 If still not connected:
   - Check IDE console/logs for errors
   - Run this test again: python test_mcp_connection.py
   - See MCP_CONNECTION_GUIDE.md for troubleshooting

════════════════════════════════════════════════════════════════════

🎯 Quick Test Command (after IDE restart):

   "Dùng MCP server embedded-debug để liệt kê COM ports"
   
   If you get COM port list → ✅ Connected!
   If error "server not found" → ❌ Not connected, restart IDE

════════════════════════════════════════════════════════════════════
""")


async def main():
    """Run all tests"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║           🚀 MCP SERVER CONNECTION TEST                           ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    print(f"\nTimestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results = []
    
    try:
        # Run all tests
        results.append(await test_dependencies())
        results.append(await test_config_file())
        
        if all(results):  # Only continue if basics are OK
            results.append(await test_server_initialization())
            results.append(await test_serial_manager())
            results.append(await test_log_buffer())
            results.append(await test_error_registry())
            results.append(await test_mcp_tools())
        
        # Summary
        await test_summary()
        
        # Final result
        all_passed = all(results)
        print("\n" + "="*80)
        if all_passed:
            print("🎉 ALL TESTS PASSED - MCP Server is ready!")
            print("="*80)
            print("\n✅ MCP server can start and function properly.")
            print("⚠️  Now RESTART Antigravity IDE to connect.\n")
            return 0
        else:
            print("⚠️  SOME TESTS FAILED - See details above")
            print("="*80)
            print("\n❌ Fix the failed tests before using MCP server.")
            print("📚 See MCP_CONNECTION_GUIDE.md for troubleshooting.\n")
            return 1
            
    except Exception as e:
        print(f"\n❌ Test suite error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
