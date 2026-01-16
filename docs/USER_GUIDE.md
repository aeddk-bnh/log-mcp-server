# 📘 Hướng Dẫn Sử Dụng Embedded Debug MCP

Server MCP (Model Context Protocol) chuyên dụng cho việc debug thiết bị nhúng qua cổng Serial/UART.

## 🚀 Cài Đặt

1.  **Yêu cầu**: Python 3.10+
2.  **Cài dependencies**:
    ```powershell
    pip install .
    # Hoặc cài thủ công
    pip install "mcp[cli]" pyserial
    ```

## 🔌 Kết Nối Thiết Bị

1.  **Cắm thiết bị vào cổng USB**.
2.  **Khởi động Server**:
    ```powershell
    fastmcp dev .\run_server.py
    ```
    *Server sẽ tự động quét và kết nối với thiết bị Serial có sẵn đầu tiên.*

## 🔍 Xem Log & Debug

### Cách 1: Dùng Script Monitor (Khuyên dùng)
Chạy file batch ở thư mục gốc để xem log thời gian thực:
```powershell
.\monitor.bat
```
*(Ấn Ctrl+C để thoát)*

### Cách 2: Qua MCP Inspector
```powershell
npx @modelcontextprotocol/inspector fastmcp dev .\run_server.py
```
Dùng tool `get_recent_logs` để lấy log.

## 🛠️ Xử Lý Lỗi (Troubleshooting)

### 1. Không kết nối được (`connected: false`)
- **Kiểm tra dây cáp**: Rút ra cắm lại.
- **Check Driver**: Đảm bảo COM port hiện trong Device Manager.
- **Restart Server**: Tắt server đi bật lại để nó scan lại port.

### 2. Bị Spam Log Lỗi / "Ma" (Zombie Process)
Nếu bạn thấy log chạy liên tục các dòng lỗi `ClearCommError` hoặc `PermissionError` mà không dừng được:
- **Nguyên nhân**: Có một tiến trình Python cũ bị treo (Zombie) đang chiếm cổng COM.
- **Cách sửa**:
    1.  Tắt Server hiện tại.
    2.  Chạy lệnh diệt Python:
        ```powershell
        taskkill /F /IM python.exe
        ```
    3.  Xóa log cũ:
        ```powershell
        del server.log
        ```
    4.  Khởi động lại Server.

## 📋 Danh Sách Tool Hỗ Trợ

- `list_serial_ports`: Liệt kê cổng COM.
- `connect_device`: Kết nối thủ công (thường không cần vì có tự động).
- `disconnect_device`: Ngắt kết nối.
- `get_recent_logs`: Lấy 100 dòng log mới nhất.
- `search_logs`: Tìm kiếm trong log (có hỗ trợ Regex).
- `send_command`: Gửi lệnh text xuống thiết bị.
- `read_memory_hex`: Đọc bộ nhớ (nếu thiết bị hỗ trợ).
