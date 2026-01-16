"""
Verification script for implementation tasks 7-9.

This script verifies the basic functionality of:
- Task 7: Memory Tools
- Task 8: Device Resources
- Task 9: Debug Prompts
"""

import sys
import asyncio
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


async def test_memory_tools():
    """Test Memory Tools implementation"""
    print("=" * 60)
    print("TESTING MEMORY TOOLS (Task 7)")
    print("=" * 60)
    
    try:
        # Import the tools module
        from embedded_debug_mcp.tools import memory_tools
        print("✓ Successfully imported memory_tools module")
        
        # Test 1: Check MCP instance exists
        assert hasattr(memory_tools, 'mcp'), "Should have mcp instance"
        print("✓ MCP instance exists")
        
        # Test 2: Check format_hex_dump helper function
        test_data = b"Hello World!\x00\x00\x00\x00"
        hex_dump = memory_tools.format_hex_dump(test_data, 0x1000)
        assert len(hex_dump) > 0, "Should return formatted hex dump"
        assert "00001000:" in hex_dump, "Should include base address"
        assert "Hello World" in hex_dump, "Should include ASCII representation"
        print("✓ format_hex_dump works correctly")
        print(f"  Sample output:\n  {hex_dump.split(chr(10))[0]}")
        
        # Test 3: Test hex dump with multiple rows
        large_data = b"A" * 32  # 2 rows
        hex_dump = memory_tools.format_hex_dump(large_data, 0x2000)
        lines = hex_dump.split("\n")
        assert len(lines) == 2, f"Should have 2 lines, got {len(lines)}"
        assert "00002000:" in lines[0], "First line should start at base address"
        assert "00002010:" in lines[1], "Second line should be offset by 16"
        print("✓ format_hex_dump handles multiple rows")
        
        # Test 4: Test read_memory_hex tool (access underlying function)
        read_mem_fn = memory_tools.read_memory_hex.fn if hasattr(memory_tools.read_memory_hex, 'fn') else memory_tools.read_memory_hex
        result = await read_mem_fn("0x1000", 32)
        assert "success" in result, "Should have success field"
        # Note: Will fail if device not connected, which is expected
        print(f"✓ read_memory_hex callable (success={result.get('success', False)})")
        
        # Test 5: Test invalid address
        result = await read_mem_fn("invalid", 32)
        assert result["success"] is False, "Should fail for invalid address"
        assert "error" in result, "Should have error message"
        print("✓ read_memory_hex handles invalid address")
        
        # Test 6: Test invalid size
        result = await read_mem_fn("0x1000", 0)
        assert result["success"] is False, "Should fail for invalid size"
        print("✓ read_memory_hex handles invalid size")
        
        print("✅ MEMORY TOOLS: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"❌ MEMORY TOOLS TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def test_device_resources():
    """Test Device Resources implementation"""
    print("=" * 60)
    print("TESTING DEVICE RESOURCES (Task 8)")
    print("=" * 60)
    
    try:
        # Import the resources module
        from embedded_debug_mcp.resources import device_resources
        import json
        print("✓ Successfully imported device_resources module")
        
        # Test 1: Check MCP instance exists
        assert hasattr(device_resources, 'mcp'), "Should have mcp instance"
        print("✓ MCP instance exists")
        
        # Test 2: Check service instances exist
        assert hasattr(device_resources, 'serial_manager'), "Should have serial_manager"
        assert hasattr(device_resources, 'log_buffer'), "Should have log_buffer"
        assert hasattr(device_resources, 'error_registry'), "Should have error_registry"
        print("✓ Service instances exist")
        
        # Test 3: device://status resource
        status_fn = device_resources.get_device_status_resource.fn if hasattr(device_resources.get_device_status_resource, 'fn') else device_resources.get_device_status_resource
        result = await status_fn()
        assert result, "Should return JSON string"
        data = json.loads(result)
        assert isinstance(data, dict), "Should be valid JSON object"
        print("✓ device://status returns valid JSON")
        
        # Test 4: device://logs/recent resource
        logs_fn = device_resources.get_recent_logs_resource.fn if hasattr(device_resources.get_recent_logs_resource, 'fn') else device_resources.get_recent_logs_resource
        result = await logs_fn()
        data = json.loads(result)
        assert "count" in data, "Should have count field"
        assert "logs" in data, "Should have logs field"
        print(f"✓ device://logs/recent returns valid JSON (count={data['count']})")
        
        # Test 5: device://logs/errors resource
        errors_fn = device_resources.get_error_logs_resource.fn if hasattr(device_resources.get_error_logs_resource, 'fn') else device_resources.get_error_logs_resource
        result = await errors_fn()
        data = json.loads(result)
        assert "count" in data, "Should have count field"
        assert "logs" in data, "Should have logs field"
        print(f"✓ device://logs/errors returns valid JSON (count={data['count']})")
        
        # Test 6: device://errors/registry resource
        registry_fn = device_resources.get_error_registry_resource.fn if hasattr(device_resources.get_error_registry_resource, 'fn') else device_resources.get_error_registry_resource
        result = await registry_fn()
        data = json.loads(result)
        assert "count" in data, "Should have count field"
        assert "errors" in data, "Should have errors field"
        assert data["count"] > 0, "Should have error codes in registry"
        print(f"✓ device://errors/registry returns valid JSON (count={data['count']})")
        
        print("✅ DEVICE RESOURCES: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"❌ DEVICE RESOURCES TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def test_debug_prompts():
    """Test Debug Prompts implementation"""
    print("=" * 60)
    print("TESTING DEBUG PROMPTS (Task 9)")
    print("=" * 60)
    
    try:
        # Import the prompts module
        from embedded_debug_mcp.prompts import debug_prompts
        print("✓ Successfully imported debug_prompts module")
        
        # Test 1: Check MCP instance exists
        assert hasattr(debug_prompts, 'mcp'), "Should have mcp instance"
        print("✓ MCP instance exists")
        
        # Test 2: Check ErrorRegistry instance exists
        assert hasattr(debug_prompts, 'error_registry'), "Should have error_registry"
        print("✓ ErrorRegistry instance exists")
        
        # Test 3: analyze_crash prompt
        crash_fn = debug_prompts.analyze_crash.fn if hasattr(debug_prompts.analyze_crash, 'fn') else debug_prompts.analyze_crash
        result = await crash_fn("ERROR: System crashed", "Device was processing payment")
        assert result, "Should return prompt string"
        assert "Crash Analysis Request" in result, "Should have crash analysis header"
        assert "ERROR: System crashed" in result, "Should include logs"
        assert "Device was processing payment" in result, "Should include context"
        print("✓ analyze_crash generates prompt template")
        
        # Test 4: explain_error prompt for known error
        explain_fn = debug_prompts.explain_error.fn if hasattr(debug_prompts.explain_error, 'fn') else debug_prompts.explain_error
        result = await explain_fn("E_B01")
        assert result, "Should return prompt string"
        assert "E_B01" in result, "Should include error code"
        assert "Printer paper empty" in result, "Should include error description"
        assert "Troubleshooting Steps" in result, "Should have troubleshooting section"
        print("✓ explain_error looks up error from registry")
        
        # Test 5: explain_error prompt for unknown error
        result = await explain_fn("E_UNKNOWN")
        assert result, "Should return prompt string"
        assert "Unknown Error Code" in result, "Should indicate unknown error"
        assert "E_UNKNOWN" in result, "Should include the error code"
        print("✓ explain_error handles unknown error codes")
        
        # Test 6: suggest_fix prompt
        fix_fn = debug_prompts.suggest_fix.fn if hasattr(debug_prompts.suggest_fix, 'fn') else debug_prompts.suggest_fix
        result = await fix_fn("E_B01", "Printer stopped responding")
        assert result, "Should return prompt string"
        assert "Fix Suggestion Request" in result, "Should have fix header"
        assert "E_B01" in result, "Should include error code"
        assert "Printer stopped responding" in result, "Should include logs"
        print("✓ suggest_fix generates fix suggestion template")
        
        # Test 7: debug_session prompt
        session_fn = debug_prompts.debug_session.fn if hasattr(debug_prompts.debug_session, 'fn') else debug_prompts.debug_session
        result = await session_fn("Device not responding to commands")
        assert result, "Should return prompt string"
        assert "Guided Debug Session" in result, "Should have session header"
        assert "Device not responding to commands" in result, "Should include issue description"
        assert "Step 1" in result, "Should have step-by-step guide"
        assert "Information Gathering" in result, "Should have diagnostic steps"
        print("✓ debug_session generates interactive debugging template")
        
        print("✅ DEBUG PROMPTS: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"❌ DEBUG PROMPTS TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def main():
    """Run all tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "IMPLEMENTATION TASKS 7-9 VERIFICATION" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    print()
    
    results = []
    
    # Test Task 7
    results.append(await test_memory_tools())
    
    # Test Task 8
    results.append(await test_device_resources())
    
    # Test Task 9
    results.append(await test_debug_prompts())
    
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
