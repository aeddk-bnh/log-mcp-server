"""
Verification script for implementation tasks 1-3.

This script verifies the basic functionality of:
- Task 1: Error Registry
- Task 2: Log Buffer  
- Task 3: Serial Manager
"""

import sys
import asyncio
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from embedded_debug_mcp.error_registry import ErrorRegistry, ErrorInfo
from embedded_debug_mcp.log_buffer import LogBuffer, LogEntry
from embedded_debug_mcp.serial_manager import SerialManager


def test_error_registry():
    """Test Error Registry implementation"""
    print("=" * 60)
    print("TESTING ERROR REGISTRY (Task 1)")
    print("=" * 60)
    
    try:
        # Test: Load from YAML
        registry = ErrorRegistry("config/error_codes.yaml")
        print("✓ Successfully loaded error codes from YAML")
        
        # Test: Get specific error
        error = registry.get_error("E_B01")
        assert error is not None, "E_B01 should exist"
        assert error.code == "E_B01"
        assert error.description == "Printer paper empty"
        assert error.error_type == "HW"
        assert error.severity == "warning"
        print(f"✓ get_error('E_B01'): {error.code} - {error.description}")
        
        # Test: Get non-existent error
        error = registry.get_error("NONEXISTENT")
        assert error is None, "Nonexistent error should return None"
        print("✓ get_error('NONEXISTENT') returns None")
        
        # Test: Get all errors
        all_errors = registry.get_all()
        assert len(all_errors) > 0, "Should have loaded errors"
        print(f"✓ get_all() returned {len(all_errors)} errors")
        
        # Test: Get by type
        hw_errors = registry.get_by_type("HW")
        assert len(hw_errors) == 5, f"Should have 5 HW errors, got {len(hw_errors)}"
        print(f"✓ get_by_type('HW') returned {len(hw_errors)} errors")
        
        network_errors = registry.get_by_type("NETWORK")
        assert len(network_errors) == 3, f"Should have 3 NETWORK errors"
        print(f"✓ get_by_type('NETWORK') returned {len(network_errors)} errors")
        
        print("✅ ERROR REGISTRY: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"❌ ERROR REGISTRY TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def test_log_buffer():
    """Test Log Buffer implementation"""
    print("=" * 60)
    print("TESTING LOG BUFFER (Task 2)")
    print("=" * 60)
    
    try:
        # Test: Initialize buffer
        buffer = LogBuffer(max_size=100)
        assert len(buffer) == 0, "New buffer should be empty"
        print("✓ Created buffer with max_size=100")
        
        # Test: Add entries
        entry1 = LogEntry(
            timestamp="2026-01-15T10:00:00Z",
            tag="PAYMENT",
            level="info",
            message="Payment processed",
            raw="PAYMENT: Payment processed",
            errors=[]
        )
        buffer.add(entry1)
        assert len(buffer) == 1, "Buffer should have 1 entry"
        print("✓ Added entry, buffer size: 1")
        
        # Add more entries
        for i in range(10):
            entry = LogEntry(
                timestamp=f"2026-01-15T10:00:{i:02d}Z",
                tag="TEST",
                level="error" if i % 2 == 0 else "info",
                message=f"Test message {i}",
                raw=f"TEST: Test message {i}",
                errors=[]
            )
            buffer.add(entry)
        assert len(buffer) == 11, "Buffer should have 11 entries"
        print(f"✓ Added 10 more entries, buffer size: {len(buffer)}")
        
        # Test: Get recent
        recent = buffer.get_recent(count=5)
        assert len(recent) == 5, "Should return 5 recent entries"
        print(f"✓ get_recent(5) returned {len(recent)} entries")
        
        # Test: Get recent with filter
        error_entries = buffer.get_recent(count=100, filter_fn=lambda e: e.level == "error")
        print(f"✓ get_recent with filter returned {len(error_entries)} error entries")
        
        # Test: Text search
        results = buffer.search("payment", regex=False)
        assert len(results) == 1, "Should find 1 payment entry"
        print(f"✓ search('payment') found {len(results)} entries")
        
        # Test: Regex search
        results = buffer.search(r"Test message \d+", regex=True)
        assert len(results) == 10, "Should find 10 test messages"
        print(f"✓ regex search found {len(results)} entries")
        
        # Test: Clear
        buffer.clear()
        assert len(buffer) == 0, "Buffer should be empty after clear"
        print("✓ clear() emptied buffer")
        
        # Test: Circular buffer overflow
        small_buffer = LogBuffer(max_size=5)
        for i in range(10):
            small_buffer.add(LogEntry(
                timestamp=f"2026-01-15T10:00:{i:02d}Z",
                tag="TEST",
                level="info",
                message=f"Message {i}",
                raw=f"TEST: Message {i}",
                errors=[]
            ))
        assert len(small_buffer) == 5, "Buffer should not exceed max_size"
        print(f"✓ Circular buffer correctly limited to max_size (5)")
        
        print("✅ LOG BUFFER: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"❌ LOG BUFFER TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def test_serial_manager():
    """Test Serial Manager implementation"""
    print("=" * 60)
    print("TESTING SERIAL MANAGER (Task 3)")
    print("=" * 60)
    
    try:
        # Test: Initialize
        manager = SerialManager()
        print("✓ Created SerialManager instance")
        
        # Test: Get status (should be disconnected)
        status = manager.get_status()
        assert status.connected is False, "Should be disconnected initially"
        assert status.port is None
        assert status.baudrate is None
        print(f"✓ get_status(): connected={status.connected}")
        
        # Test: List ports
        ports = await manager.list_ports()
        print(f"✓ list_ports() returned {len(ports)} ports")
        for port in ports[:3]:  # Show first 3 ports
            print(f"  - {port.device}: {port.description}")
        
        # Test: Connect to invalid port (should fail gracefully)
        result = await manager.connect("INVALID_PORT", 115200)
        assert result is False, "Connection to invalid port should fail"
        print("✓ connect('INVALID_PORT') correctly returned False")
        
        # Test: Send command when not connected (should fail)
        result = await manager.send_command("test")
        assert result is False, "Send should fail when not connected"
        print("✓ send_command() correctly returned False when disconnected")
        
        # Test: Read when not connected (should return None)
        line = await manager.read_line()
        assert line is None, "Read should return None when not connected"
        print("✓ read_line() correctly returned None when disconnected")
        
        # Test: Disconnect when not connected (should handle gracefully)
        result = await manager.disconnect()
        assert result is True, "Disconnect should succeed even when not connected"
        print("✓ disconnect() handled gracefully when already disconnected")
        
        print("✅ SERIAL MANAGER: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"❌ SERIAL MANAGER TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def main():
    """Run all tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "IMPLEMENTATION TASKS 1-3 VERIFICATION" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    print()
    
    results = []
    
    # Test Task 1
    results.append(test_error_registry())
    
    # Test Task 2
    results.append(test_log_buffer())
    
    # Test Task 3
    results.append(await test_serial_manager())
    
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
