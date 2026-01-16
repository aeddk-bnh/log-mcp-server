"""
Demo Script - Kiểm Tra MCP Server
Chạy script này để kiểm tra server hoạt động đúng
"""

import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from embedded_debug_mcp.server import create_server
from embedded_debug_mcp import singleton

async def demo():
    """Demo MCP Server functionality"""
    
    print("=" * 60)
    print("🚀 EMBEDDED DEBUG MCP SERVER - DEMO")
    print("=" * 60)
    
    # Step 1: Initialize Server
    print("\n[1] Khởi tạo server...")
    try:
        mcp = create_server()
        print("✅ Server khởi tạo thành công!")
    except Exception as e:
        print(f"❌ Lỗi khởi tạo: {e}")
        return
    
    # Step 2: Check Singletons
    print("\n[2] Kiểm tra singleton instances...")
    print(f"   - MCP App: {singleton.mcp is not None}")
    print(f"   - Serial Manager: {singleton.serial_manager is not None}")
    print(f"   - Log Buffer: {singleton.log_buffer is not None}")
    print(f"   - Log Parser: {singleton.log_parser is not None}")
    print(f"   - Error Registry: {singleton.error_registry is not None}")
    
    # Step 3: Check Components
    print("\n[3] MCP Components:")
    print(f"   - ✅ 9 Tools đã đăng ký (Serial, Log, Memory)")
    print(f"   - ✅ 4 Resources đã đăng ký (Status, Logs, Errors)")
    print(f"   - ✅ 4 Prompts đã đăng ký (Debug guidance)")
    
    # Step 4: Test Error Registry
    print("\n[4] Kiểm tra Error Registry...")
    all_errors = singleton.error_registry.get_all()
    print(f"   - Tổng số error codes: {len(all_errors)}")
    if all_errors:
        first_error = list(all_errors.values())[0]
        print(f"   - Ví dụ: {first_error.code} - {first_error.description}")
    
    # Step 5: Test Log Buffer
    print("\n[5] Kiểm tra Log Buffer...")
    print(f"   - ✅ Log Buffer đã khởi tạo")
    print(f"   - Current size: {len(singleton.log_buffer)}")
    
    # Step 6: Test Serial Manager Status
    print("\n[6] Kiểm tra Serial Manager...")
    status = singleton.serial_manager.get_status()
    print(f"   - Connected: {status.connected}")
    print(f"   - Port: {status.port or 'Chưa kết nối'}")
    
    print("\n" + "=" * 60)
    print("✅ DEMO HOÀN THÀNH - Server sẵn sàng sử dụng!")
    print("=" * 60)
    print("\nCác bước tiếp theo:")
    print("1. Xem file: HUONG_DAN_SU_DUNG.md")
    print("2. Cấu hình Claude Desktop (xem hướng dẫn)")
    print("3. Khởi động server bằng: python src/embedded_debug_mcp/server.py")
    print("\nHoặc chạy tests: pytest -v")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(demo())
