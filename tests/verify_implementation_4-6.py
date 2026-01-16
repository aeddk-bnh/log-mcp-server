"""
Verification script for implementation tasks 4-6.

This script verifies the basic functionality of:
- Task 4: Log Parser
- Task 5: Serial Tools (MCP Interface)
- Task 6: Log Tools (MCP Interface)
"""

import sys
import asyncio
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from embedded_debug_mcp.error_registry import ErrorRegistry
from embedded_debug_mcp.log_parser import LogParser
from embedded_debug_mcp.log_buffer import LogBuffer


def test_log_parser():
    """Test Log Parser implementation"""
    print("=" * 60)
    print("TESTING LOG PARSER (Task 4)")
    print("=" * 60)
    
    try:
        # Initialize dependencies
        registry = ErrorRegistry("config/error_codes.yaml")
        parser = LogParser(registry)
        print("✓ Created LogParser instance")
        
        # Test 1: Parse TAG: message format
        entry = parser.parse_line("PRINTER: Paper loaded successfully")
        assert entry.tag == "PRINTER", f"Expected tag 'PRINTER', got '{entry.tag}'"
        assert entry.message == "Paper loaded successfully"
        assert entry.raw == "PRINTER: Paper loaded successfully"
        print(f"✓ Parsed TAG:message format: {entry.tag} - {entry.message}")
        
        # Test 2: Detect error codes
        entry = parser.parse_line("PRINTER: E_B01 detected")
        assert "E_B01" in entry.errors, "Should detect E_B01"
        assert entry.level == "error", "Should infer level as 'error'"
        print(f"✓ Detected error code: {entry.errors}")
        
        # Test 3: Detect multiple error codes
        entry = parser.parse_line("SYSTEM: E_B01 and E_B02 detected")
        assert len(entry.errors) == 2, f"Should detect 2 errors, got {len(entry.errors)}"
        assert "E_B01" in entry.errors
        assert "E_B02" in entry.errors
        print(f"✓ Detected multiple error codes: {entry.errors}")
        
        # Test 4: Infer level from "error" keyword
        entry = parser.parse_line("NETWORK: Connection error occurred")
        assert entry.level == "error", "Should infer 'error' from keyword"
        print(f"✓ Inferred level 'error' from keyword")
        
        # Test 5: Infer level from "warn" keyword
        entry = parser.parse_line("SYSTEM: Warning: Low battery")
        assert entry.level == "warning", "Should infer 'warning' from keyword"
        print(f"✓ Inferred level 'warning' from keyword")
        
        # Test 6: Default level is "debug"
        entry = parser.parse_line("INFO: System running normally")
        assert entry.level == "debug", "Default level should be 'debug'"
        print(f"✓ Default level is 'debug'")
        
        # Test 7: Handle malformed lines (no colon)
        entry = parser.parse_line("This is a malformed line")
        assert entry.tag == "UNKNOWN", "Malformed line should have UNKNOWN tag"
        assert entry.message == "This is a malformed line"
        print(f"✓ Handled malformed line: tag={entry.tag}")
        
        # Test 8: Timestamp is ISO8601
        entry = parser.parse_line("TEST: Message")
        assert "T" in entry.timestamp, "Timestamp should be ISO8601 format"
        assert entry.timestamp.endswith("Z") or "+" in entry.timestamp, "Should have timezone"
        print(f"✓ Timestamp is ISO8601: {entry.timestamp}")
        
        print("✅ LOG PARSER: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"❌ LOG PARSER TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def test_serial_tools():
    """Test Serial Tools MCP interface"""
    print("=" * 60)
    print("TESTING SERIAL TOOLS (Task 5)")
    print("=" * 60)
    
    try:
        # Import the tools module
        from embedded_debug_mcp.tools import serial_tools
        print("✓ Successfully imported serial_tools module")
        
        # Test 1: Check MCP instance exists
        assert hasattr(serial_tools, 'mcp'), "Should have mcp instance"
        print("✓ MCP instance exists")
        
        # Test 2: Check SerialManager instance exists
        assert hasattr(serial_tools, 'serial_manager'), "Should have serial_manager instance"
        print("✓ SerialManager instance exists")
        
        # Test 3: List serial ports - access underlying function
        list_ports_fn = serial_tools.list_serial_ports.fn if hasattr(serial_tools.list_serial_ports, 'fn') else serial_tools.list_serial_ports
        result = await list_ports_fn()
        assert "success" in result, "Should have success field"
        assert result["success"] is True, "Should succeed"
        assert "ports" in result, "Should have ports field"
        print(f"✓ list_serial_ports: Found {len(result['ports'])} ports")
        
       # Test 4: Get device status (should be disconnected)
        get_status_fn = serial_tools.get_device_status.fn if hasattr(serial_tools.get_device_status, 'fn') else serial_tools.get_device_status
        result = await get_status_fn()
        assert result["success"] is True
        assert result["status"]["connected"] is False
        print(f"✓ get_device_status: connected={result['status']['connected']}")
        
        # Test 5: Send command without connection (should fail gracefully)
        send_cmd_fn = serial_tools.send_command.fn if hasattr(serial_tools.send_command, 'fn') else serial_tools.send_command
        result = await send_cmd_fn("test")
        assert result["success"] is False, "Should fail when not connected"
        print("✓ send_command fails gracefully when not connected")
        
        # Test 6: Connect to invalid port (should fail gracefully)
        connect_fn = serial_tools.connect_device.fn if hasattr(serial_tools.connect_device, 'fn') else serial_tools.connect_device
        result = await connect_fn("INVALID_PORT")
        assert result["success"] is False, "Connection to invalid port should fail"
        print("✓ connect_device fails gracefully for invalid port")
        
        # Test 7: Disconnect when not connected (should handle gracefully)
        disconnect_fn = serial_tools.disconnect_device.fn if hasattr(serial_tools.disconnect_device, 'fn') else serial_tools.disconnect_device
        result = await disconnect_fn()
        # Should succeed even if not connected
        print(f"✓ disconnect_device handled gracefully")
        
        print("✅ SERIAL TOOLS: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"❌ SERIAL TOOLS TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def test_log_tools():
    """Test Log Tools MCP interface"""
    print("=" * 60)
    print("TESTING LOG TOOLS (Task 6)")
    print("=" * 60)
    
    try:
        # Import the tools module
        from embedded_debug_mcp.tools import log_tools
        print("✓ Successfully imported log_tools module")
        
        # Test 1: Check MCP instance exists
        assert hasattr(log_tools, 'mcp'), "Should have mcp instance"
        print("✓ MCP instance exists")
        
        # Test 2: Check instances exist
        assert hasattr(log_tools, 'log_buffer'), "Should have log_buffer instance"
        assert hasattr(log_tools, 'log_parser'), "Should have log_parser instance"
        print("✓ LogBuffer and LogParser instances exist")
        
        # Add some test data to the buffer
        from embedded_debug_mcp.log_buffer import LogEntry
        for i in range(5):
            entry = LogEntry(
                timestamp=f"2026-01-15T10:00:{i:02d}Z",
                tag="TEST",
                level="error" if i % 2 == 0 else "info",
                message=f"Test message {i}",
                raw=f"TEST: Test message {i}",
                errors=["E_B01"] if i % 2 == 0 else []
            )
            log_tools.log_buffer.add(entry)
        print("✓ Added 5 test log entries")
        
        # Access underlying functions
        get_recent_fn = log_tools.get_recent_logs.fn if hasattr(log_tools.get_recent_logs, 'fn') else log_tools.get_recent_logs
        search_fn = log_tools.search_logs.fn if hasattr(log_tools.search_logs, 'fn') else log_tools.search_logs
        get_errors_fn = log_tools.get_errors.fn if hasattr(log_tools.get_errors, 'fn') else log_tools.get_errors
        clear_fn = log_tools.clear_log_buffer.fn if hasattr(log_tools.clear_log_buffer, 'fn') else log_tools.clear_log_buffer
        
        # Test 3: Get recent logs
        result = await get_recent_fn(count=10)
        assert result["success"] is True
        assert result["count"] == 5, f"Should have 5 logs, got {result['count']}"
        print(f"✓ get_recent_logs: Retrieved {result['count']} logs")
        
        # Test 4: Get recent logs with level filter
        result = await get_recent_fn(count=10, filter="level:error")
        assert result["success"] is True
        assert result["count"] == 3, f"Should have 3 error logs, got {result['count']}"
        print(f"✓ get_recent_logs with filter: Retrieved {result['count']} error logs")
        
        # Test 5: Get recent logs with tag filter
        result = await get_recent_fn(count=10, filter="tag:TEST")
        assert result["success"] is True
        assert result["count"] == 5, f"Should have 5 TEST logs, got {result['count']}"
        print(f"✓ get_recent_logs with tag filter: Retrieved {result['count']} TEST logs")
        
        # Test 6: Search logs (text)
        result = await search_fn("Test message", regex=False)
        assert result["success"] is True
        assert result["count"] == 5, f"Should find 5 matches"
        print(f"✓ search_logs (text): Found {result['count']} matches")
        
        # Test 7: Search logs (regex)
        result = await search_fn(r"message \d+", regex=True)
        assert result["success"] is True
        assert result["count"] == 5, f"Should find 5 matches with regex"
        print(f"✓ search_logs (regex): Found {result['count']} matches")
        
        # Test 8: Get errors
        result = await get_errors_fn()
        assert result["success"] is True
        assert result["count"] == 3, f"Should have 3 error entries, got {result['count']}"
        print(f"✓ get_errors: Found {result['count']} error entries")
        
        # Test 9: Clear log buffer
        result = await clear_fn()
        assert result["success"] is True
        assert len(log_tools.log_buffer) == 0, "Buffer should be empty"
        print("✓ clear_log_buffer: Buffer cleared")
        
        # Test 10: Get recent logs after clear
        result = await get_recent_fn(count=10)
        assert result["count"] == 0, "Should have 0 logs after clear"
        print("✓ Verified buffer is empty after clear")
        
        print("✅ LOG TOOLS: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"❌ LOG TOOLS TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def main():
    """Run all tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "IMPLEMENTATION TASKS 4-6 VERIFICATION" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    print()
    
    results = []
    
    # Test Task 4
    results.append(test_log_parser())
    
    # Test Task 5
    results.append(await test_serial_tools())
    
    # Test Task 6
    results.append(await test_log_tools())
    
    # Summary
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"Tests Passed: {passed}/{total}")
    
    if all(results):
        print("\n✅ ALL IMPLEMENTATION TASKS VERIFIED SUCCESSFULLY!")
    else:
        print("\n❌ SOME TESTS FAILED - Please review output above")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
