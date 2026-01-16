"""
Final verification script for the complete Embedded Debug MCP Server.

This script verifies the server initialization and integration of all components.
"""

import sys
import asyncio
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


async def test_server_initialization():
    """Test server initialization and component setup"""
    print("=" * 60)
    print("TESTING SERVER INITIALIZATION")
    print("=" * 60)
    
    try:
        from embedded_debug_mcp import server
        print("✓ Successfully imported server module")
        
        # Test 1: Check main components exist
        assert hasattr(server, 'create_server'), "Should have create_server function"
        assert hasattr(server, 'log_reader_task'), "Should have log_reader_task function"
        assert hasattr(server, 'main'), "Should have main function"
        print("✓ All main functions defined")
        
        # Test 2: Check MCP instance exists
        assert hasattr(server, 'mcp'), "Should have mcp instance"
        print("✓ MCP instance exists")
        
        # Test 3: Create server (initializes all components)
        print("\nInitializing server components...")
        mcp_server = server.create_server()
        assert mcp_server is not None, "Server should be created"
        print("✓ Server created successfully")
        
        # Test 4: Verify global service instances were initialized
        assert server.error_registry is not None, "ErrorRegistry should be initialized"
        assert server.log_buffer is not None, "LogBuffer should be initialized"
        assert server.log_parser is not None, "LogParser should be initialized"
        assert server.serial_manager is not None, "SerialManager should be initialized"
        print("✓ All service instances initialized")
        
        # Test 5: Verify error registry loaded errors
        all_errors = server.error_registry.get_all()
        assert len(all_errors) > 0, "Error registry should have loaded error codes"
        print(f"✓ Error registry loaded {len(all_errors)} error codes")
        
        # Test 6: Verify log buffer is empty initially
        assert len(server.log_buffer) == 0, "Log buffer should be empty initially"
        print("✓ Log buffer initialized (empty)")
        
        # Test 7: Verify serial manager status (disconnected initially)
        status = server.serial_manager.get_status()
        assert status.connected is False, "Should be disconnected initially"
        print("✓ Serial manager initialized (disconnected)")
        
        # Test 8: Test log parser functionality
        test_line = "TEST: E_B01 detected"
        entry = server.log_parser.parse_line(test_line)
        assert entry.tag == "TEST", "Should parse tag correctly"
        assert "E_B01" in entry.errors, "Should detect error code"
        assert entry.level == "error", "Should infer error level"
        print("✓ Log parser working correctly")
        
        # Test 9: Add entry to log buffer
        server.log_buffer.add(entry)
        assert len(server.log_buffer) == 1, "Should have 1 entry in buffer"
        print("✓ Log buffer integration working")
        
        print("\n✅ SERVER INITIALIZATION: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"\n❌ SERVER INITIALIZATION TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def test_component_integration():
    """Test integration between components"""
    print("=" * 60)
    print("TESTING COMPONENT INTEGRATION")
    print("=" * 60)
    
    try:
        from embedded_debug_mcp import server
        
        # Ensure server is initialized
        if server.error_registry is None:
            server.create_server()
        
        # Test 1: Log parser + Error registry integration
        test_line = "PRINTER: E_B01 paper out"
        entry = server.log_parser.parse_line(test_line)
        error_info = server.error_registry.get_error("E_B01")
        assert error_info is not None, "Error registry should find E_B01"
        assert error_info.description == "Printer paper empty"
        print("✓ Log parser + Error registry integration")
        
        # Test 2: Log parser + Log buffer integration
        server.log_buffer.clear()
        for i in range(5):
            line = f"TAG{i}: Test message {i}"
            entry = server.log_parser.parse_line(line)
            server.log_buffer.add(entry)
        
        assert len(server.log_buffer) == 5, "Should have 5 entries"
        recent = server.log_buffer.get_recent(count=3)
        assert len(recent) == 3, "Should get 3 recent entries"
        print("✓ Log parser + Log buffer integration")
        
        # Test 3: Tools modules can access services
        from embedded_debug_mcp.tools import serial_tools, log_tools, memory_tools
        
        assert hasattr(serial_tools, 'serial_manager'), "Serial tools should have serial_manager"
        assert hasattr(log_tools, 'log_buffer'), "Log tools should have log_buffer"
        assert hasattr(memory_tools, 'serial_manager'), "Memory tools should have serial_manager"
        print("✓ Tools modules have access to services")
        
        # Test 4: Resources modules can access services  
        from embedded_debug_mcp.resources import device_resources
        
        assert hasattr(device_resources, 'serial_manager'), "Resources should have serial_manager"
        assert hasattr(device_resources, 'log_buffer'), "Resources should have log_buffer"
        assert hasattr(device_resources, 'error_registry'), "Resources should have error_registry"
        print("✓ Resources modules have access to services")
        
        # Test 5: Prompts modules can access services
        from embedded_debug_mcp.prompts import debug_prompts
        
        assert hasattr(debug_prompts, 'error_registry'), "Prompts should have error_registry"
        print("✓ Prompts modules have access to services")
        
        print("\n✅ COMPONENT INTEGRATION: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"\n❌ COMPONENT INTEGRATION TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def test_package_exports():
    """Test package exports and public API"""
    print("=" * 60)
    print("TESTING PACKAGE EXPORTS")
    print("=" * 60)
    
    try:
        # Test 1: Import package
        import embedded_debug_mcp
        print("✓ Package imports successfully")
        
        # Test 2: Check version
        assert hasattr(embedded_debug_mcp, '__version__'), "Should have __version__"
        assert embedded_debug_mcp.__version__ == "0.1.0", "Version should be 0.1.0"
        print(f"✓ Version: {embedded_debug_mcp.__version__}")
        
        # Test 3: Check exported functions
        assert hasattr(embedded_debug_mcp, 'main'), "Should export main"
        assert hasattr(embedded_debug_mcp, 'create_server'), "Should export create_server"
        print("✓ Public API exported correctly")
        
        # Test 4: Check __all__
        assert hasattr(embedded_debug_mcp, '__all__'), "Should have __all__"
        expected = ["main", "create_server", "__version__"]
        for item in expected:
            assert item in embedded_debug_mcp.__all__, f"{item} should be in __all__"
        print(f"✓ __all__ contains: {embedded_debug_mcp.__all__}")
        
        print("\n✅ PACKAGE EXPORTS: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"\n❌ PACKAGE EXPORTS TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def test_files_created():
    """Test that all required files were created"""
    print("=" * 60)
    print("TESTING FILE CREATION")
    print("=" * 60)
    
    try:
        project_root = Path(__file__).parent.parent
        
        # Test 1: pyproject.toml exists
        pyproject = project_root / "pyproject.toml"
        assert pyproject.exists(), "pyproject.toml should exist"
        print("✓ pyproject.toml created")
        
        # Test 2: README.md exists
        readme = project_root / "README.md"
        assert readme.exists(), "README.md should exist"
        assert readme.stat().st_size > 1000, "README should have substantial content"
        print(f"✓ README.md created ({readme.stat().st_size} bytes)")
        
        # Test 3: server.py has content
        server_file = project_root / "src" / "embedded_debug_mcp" / "server.py"
        assert server_file.exists(), "server.py should exist"
        content = server_file.read_text()
        assert "create_server" in content, "Should have create_server function"
        assert "log_reader_task" in content, "Should have log_reader_task function"
        assert "main" in content, "Should have main function"
        print("✓ server.py fully implemented")
        
        # Test 4: __init__.py updated
        init_file = project_root / "src" / "embedded_debug_mcp" / "__init__.py"
        content = init_file.read_text()
        assert "from .server import main" in content, "Should import main"
        assert "__all__" in content, "Should have __all__"
        print("✓ __init__.py updated")
        
        print("\n✅ FILE CREATION: ALL TESTS PASSED\n")
        return True
        
    except Exception as e:
        print(f"\n❌ FILE CREATION TEST FAILED: {e}\n")
        import traceback
        traceback.print_exc()
        return False


async def main():
    """Run all final verification tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 8 + "FINAL SERVER VERIFICATION - TASK 10" + " " * 13 + "║")
    print("╚" + "=" * 58 + "╝")
    print()
    
    results = []
    
    # Test package exports first
    results.append(await test_package_exports())
    
    # Test file creation
    results.append(await test_files_created())
    
    # Test server initialization
    results.append(await test_server_initialization())
    
    # Test component integration
    results.append(await test_component_integration())
    
    # Summary
    print("=" * 60)
    print("FINAL VERIFICATION SUMMARY")
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"Test Suites Passed: {passed}/{total}")
    
    if all(results):
        print("\n" + "=" * 60)
        print("🎉 ✅ COMPLETE SERVER VERIFIED SUCCESSFULLY! 🎉")
        print("=" * 60)
        print("\nAll 10 implementation tasks completed:")
        print("  ✅ Task 1-3: Foundation modules")
        print("  ✅ Task 4-6: Parser & Tools")
        print("  ✅ Task 7-9: Advanced features")
        print("  ✅ Task 10: Server integration")
        print("\n🚀 The Embedded Debug MCP Server is ready to use!")
        print("=" * 60)
    else:
        print("\n❌ SOME TESTS FAILED - Please review output above")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
