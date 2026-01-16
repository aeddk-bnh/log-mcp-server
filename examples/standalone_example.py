"""
Ví Dụ: Sử dụng MCP Server TRỰC TIẾP từ Python
KHÔNG CẦN Claude Desktop!
"""

import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from embedded_debug_mcp.server import create_server
from embedded_debug_mcp import singleton
from embedded_debug_mcp.tools import serial_tools, log_tools, memory_tools

async def main():
    """Sử dụng MCP server trực tiếp"""
    
    print("=" * 60)
    print("SỬ DỤNG MCP SERVER TRỰC TIẾP - KHÔNG CẦN CLAUDE")
    print("=" * 60)
    
    # Step 1: Khởi tạo server
    print("\n[1] Khởi tạo server...")
    mcp = create_server()
    print("✅ Server ready!")
    
    # Step 2: Liệt kê cổng COM
    print("\n[2] Liệt kê các cổng COM...")
    try:
        # Gọi trực tiếp tool function (dùng .fn để bypass decorator)
        result = await serial_tools.list_serial_ports.fn()
        
        if result["success"]:
            print(f"✅ Tìm thấy {len(result['ports'])} cổng:")
            for port in result["ports"]:
                print(f"   - {port['device']}: {port['description']}")
        else:
            print(f"❌ Lỗi: {result['error']}")
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    # Step 3: Kết nối thiết bị (ví dụ)
    print("\n[3] Thử kết nối với COM3...")
    try:
        result = await serial_tools.connect_device.fn(port="COM3", baudrate=115200)
        
        if result["success"]:
            print(f"✅ {result['message']}")
        else:
            print(f"⚠️  {result['error']}")
    except Exception as e:
        print(f"ℹ️  Không có thiết bị (bình thường nếu không cắm): {e}")
    
    # Step 4: Kiểm tra trạng thái
    print("\n[4] Kiểm tra trạng thái kết nối...")
    try:
        result = await serial_tools.get_device_status.fn()
        status = result["status"]
        print(f"   - Connected: {status['connected']}")
        print(f"   - Port: {status['port'] or 'N/A'}")
        print(f"   - Baudrate: {status['baudrate'] or 'N/A'}")
    except Exception as e:
        print(f"❌ Lỗi: {e}")
    
    # Step 5: Lấy log (nếu có)
    print("\n[5] Lấy log gần nhất...")
    try:
        result = await log_tools.get_recent_logs.fn(count=10)
        
        if result["success"]:
            print(f"✅ Có {result['count']} log entries")
            for log in result["logs"][:3]:  # Hiển thị 3 dòng đầu
                print(f"   [{log['level']}] {log['tag']}: {log['message']}")
        else:
            print(f"⚠️  {result['error']}")
    except Exception as e:
        print(f"ℹ️  Chưa có log: {e}")
    
    # Step 6: Đọc memory (ví dụ - sẽ fail nếu không kết nối)
    print("\n[6] Thử đọc memory...")
    try:
        result = await memory_tools.read_memory_hex.fn(address="0x1000", size=64)
        
        if result["success"]:
            print(f"✅ Memory dump tại {result['address']}:")
            print(result["data"][:200] + "...")  # Hiển thị 200 ký tự đầu
        else:
            print(f"⚠️  {result['error']}")
    except Exception as e:
        print(f"ℹ️  Không thể đọc (chưa kết nối thiết bị): {e}")
    
    # Step 7: Sử dụng Error Registry
    print("\n[7] Tra cứu mã lỗi E_B01...")
    error_info = singleton.error_registry.get_error("E_B01")
    if error_info:
        print(f"✅ {error_info.code}: {error_info.description}")
        print(f"   Type: {error_info.error_type}")
        print(f"   Severity: {error_info.severity}")
    else:
        print("⚠️  Không tìm thấy")
    
    print("\n" + "=" * 60)
    print("✅ HOÀN THÀNH - Bạn có thể gọi bất kỳ tool nào!")
    print("=" * 60)
    print("\nKhông cần Claude Desktop!")
    print("Chỉ cần import và gọi các function trong:")
    print("  - serial_tools")
    print("  - log_tools")
    print("  - memory_tools")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
