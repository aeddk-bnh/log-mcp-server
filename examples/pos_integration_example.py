"""
Ví Dụ: Tích Hợp MCP Server vào Ứng Dụng POS của Bạn
Không cần Claude Desktop!
"""

import asyncio
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from embedded_debug_mcp.server import create_server
from embedded_debug_mcp import singleton
from embedded_debug_mcp.tools import serial_tools, log_tools

class POSDebugger:
    """
    Class để tích hợp debug vào POS app của bạn
    """
    
    def __init__(self):
        """Khởi tạo debugger"""
        print("🔧 Khởi tạo POS Debugger...")
        create_server()
        print("✅ Debugger ready!")
    
    async def auto_connect(self, preferred_ports=None):
        """
        Tự động kết nối với thiết bị
        
        Args:
            preferred_ports: List các cổng ưu tiên, vd: ["COM3", "COM4"]
        
        Returns:
            True nếu kết nối thành công
        """
        print("\n🔍 Đang tìm thiết bị...")
        
        # Liệt kê tất cả cổng
        result = await serial_tools.list_serial_ports.fn()
        
        if not result["success"]:
            print("❌ Không thể liệt kê cổng")
            return False
        
        available_ports = [p["device"] for p in result["ports"]]
        print(f"📍 Tìm thấy {len(available_ports)} cổng: {available_ports}")
        
        # Thử kết nối theo thứ tự ưu tiên
        ports_to_try = preferred_ports if preferred_ports else available_ports
        
        for port in ports_to_try:
            if port not in available_ports:
                continue
            
            print(f"🔌 Thử kết nối {port}...")
            result = await serial_tools.connect_device.fn(port=port, baudrate=115200)
            
            if result["success"]:
                print(f"✅ Đã kết nối với {port}")
                return True
            else:
                print(f"⚠️  {port} thất bại")
        
        print("❌ Không kết nối được thiết bị nào")
        return False
    
    async def check_device_health(self):
        """
        Kiểm tra sức khỏe thiết bị
        
        Returns:
            Dict với thông tin health check
        """
        print("\n🏥 Kiểm tra sức khỏe thiết bị...")
        
        health = {
            "connected": False,
            "errors": [],
            "warnings": [],
            "status": "UNKNOWN"
        }
        
        # Kiểm tra kết nối
        status_result = await serial_tools.get_device_status.fn()
        health["connected"] = status_result["status"]["connected"]
        
        if not health["connected"]:
            health["status"] = "DISCONNECTED"
            print("❌ Thiết bị không kết nối")
            return health
        
        print("✅ Thiết bị đã kết nối")
        
        # Kiểm tra log errors
        errors_result = await log_tools.get_errors.fn()
        
        if errors_result["success"] and errors_result["count"] > 0:
            health["errors"] = errors_result["logs"]
            print(f"⚠️  Phát hiện {errors_result['count']} errors")
            
            # Phân loại theo severity
            for log in errors_result["logs"]:
                for error_code in log.get("errors", []):
                    error_info = singleton.error_registry.get_error(error_code)
                    if error_info:
                        if error_info.severity in ["error", "critical"]:
                            health["status"] = "CRITICAL"
                        elif error_info.severity == "warning":
                            health["warnings"].append(error_code)
        
        if health["status"] == "UNKNOWN":
            health["status"] = "HEALTHY"
            print("✅ Thiết bị khỏe mạnh")
        
        return health
    
    async def diagnose_error(self, error_code: str):
        """
        Chẩn đoán một mã lỗi cụ thể
        
        Args:
            error_code: Mã lỗi cần chẩn đoán (vd: "E_B01")
        
        Returns:
            Dict với thông tin chẩn đoán
        """
        print(f"\n🔍 Chẩn đoán lỗi {error_code}...")
        
        error_info = singleton.error_registry.get_error(error_code)
        
        if not error_info:
            print(f"❌ Không tìm thấy thông tin về {error_code}")
            return None
        
        diagnosis = {
            "code": error_info.code,
            "description": error_info.description,
            "type": error_info.error_type,
            "severity": error_info.severity,
            "occurrences": []
        }
        
        # Tìm tất cả lần xuất hiện trong log
        logs_result = await log_tools.search_logs.fn(query=error_code, regex=False)
        
        if logs_result["success"]:
            diagnosis["occurrences"] = logs_result["logs"]
            print(f"📊 Lỗi xuất hiện {logs_result['count']} lần")
        
        print(f"ℹ️  {error_info.description}")
        print(f"   Type: {error_info.error_type}")
        print(f"   Severity: {error_info.severity}")
        
        return diagnosis
    
    async def send_test_command(self, command: str):
        """
        Gửi lệnh test đến thiết bị
        
        Args:
            command: Lệnh cần gửi
        
        Returns:
            True nếu gửi thành công
        """
        print(f"\n📤 Gửi lệnh: {command}")
        
        result = await serial_tools.send_command.fn(command=command)
        
        if result["success"]:
            print(f"✅ {result['message']}")
            return True
        else:
            print(f"❌ {result['error']}")
            return False
    
    def get_error_statistics(self):
        """
        Thống kê lỗi từ log buffer
        
        Returns:
            Dict với thống kê lỗi
        """
        print("\n📊 Thống kê lỗi...")
        
        all_logs = singleton.log_buffer.get_recent(count=10000)
        
        stats = {
            "total_logs": len(all_logs),
            "error_count": 0,
            "errors_by_code": {},
            "errors_by_type": {}
        }
        
        for log in all_logs:
            if log.errors:
                stats["error_count"] += 1
                
                for error_code in log.errors:
                    # Đếm theo code
                    stats["errors_by_code"][error_code] = \
                        stats["errors_by_code"].get(error_code, 0) + 1
                    
                    # Đếm theo type
                    error_info = singleton.error_registry.get_error(error_code)
                    if error_info:
                        error_type = error_info.error_type
                        stats["errors_by_type"][error_type] = \
                            stats["errors_by_type"].get(error_type, 0) + 1
        
        print(f"   Total logs: {stats['total_logs']}")
        print(f"   Logs with errors: {stats['error_count']}")
        
        if stats["errors_by_code"]:
            print("\n   Top errors:")
            sorted_errors = sorted(
                stats["errors_by_code"].items(),
                key=lambda x: x[1],
                reverse=True
            )
            for code, count in sorted_errors[:5]:
                print(f"     - {code}: {count} lần")
        
        return stats


async def integration_demo():
    """Demo tích hợp vào POS app"""
    
    print("=" * 70)
    print("DEMO: TÍCH HỢP MCP DEBUGGER VÀO ỨNG DỤNG POS")
    print("=" * 70)
    
    # Tạo debugger instance
    debugger = POSDebugger()
    
    # Tự động kết nối
    connected = await debugger.auto_connect(
        preferred_ports=["COM3", "COM4", "COM10"]
    )
    
    # Health check
    health = await debugger.check_device_health()
    print(f"\n🏥 Trạng thái: {health['status']}")
    
    # Chẩn đoán lỗi cụ thể (nếu có)
    await debugger.diagnose_error("E_B01")
    
    # Thống kê
    stats = debugger.get_error_statistics()
    
    # Gửi test command (nếu cần)
    if connected:
        await debugger.send_test_command("status")
    
    print("\n" + "=" * 70)
    print("✅ DEMO HOÀN THÀNH")
    print("=" * 70)
    print("\nBạn có thể:")
    print("1. Tích hợp class POSDebugger vào app của bạn")
    print("2. Gọi các method khi cần debug")
    print("3. Không cần Claude Desktop!")
    print("=" * 70)


if __name__ == "__main__":
    asyncio.run(integration_demo())
