# Hướng dẫn sử dụng Embedded Debug MCP Server trong Antigravity IDE

## 📋 Tổng quan

MCP Server này cung cấp các công cụ để debug thiết bị embedded thông qua cổng serial. Bạn có thể sử dụng nó trực tiếp trong Antigravity IDE.

## 🔧 Cài đặt

### Bước 1: Cài đặt dependencies

```bash
cd d:\pos\embedded-debug-mcp
pip install -r requirements.txt
```

### Bước 2: Kiểm tra cấu hình MCP

File cấu hình MCP đã được thiết lập tại:
`C:\Users\Lenovo\AppData\Roaming\Antigravity\User\mcp.json`

```json
{
  "servers": {
    "embedded-debug": {
      "command": "python",
      "args": [
        "d:\\pos\\embedded-debug-mcp\\run_server.py"
      ],
      "description": "Embedded Device Debug Server",
      "autoStart": true
    }
  }
}
```

### Bước 3: Khởi động lại Antigravity IDE

Để MCP server được tải, bạn cần:
1. **Đóng hoàn toàn Antigravity IDE**
2. **Mở lại Antigravity IDE**
3. Server sẽ tự động khởi động (do `autoStart: true`)

## 🚀 Sử dụng MCP Tools trong Antigravity

### 1. Liệt kê các cổng COM

Trong Antigravity IDE, bạn có thể yêu cầu AI:

```
Hãy dùng MCP tool list_serial_ports để liệt kê các cổng COM
```

Hoặc gọi trực tiếp:
```
@embedded-debug list_serial_ports()
```

### 2. Kết nối thiết bị

```
Hãy kết nối tới COM10 với baudrate 115200
```

Hoặc:
```
@embedded-debug connect_device(port="COM10", baudrate=115200)
```

### 3. Xem trạng thái thiết bị

```
Kiểm tra trạng thái kết nối thiết bị
```

Hoặc:
```
@embedded-debug get_device_status()
```

### 4. Đọc logs

```
Lấy 50 dòng log gần nhất
```

Hoặc:
```
@embedded-debug get_recent_logs(count=50)
```

### 5. Tìm kiếm lỗi

```
Tìm tất cả các lỗi trong log
```

Hoặc:
```
@embedded-debug get_errors()
```

## 📚 Danh sách Tools có sẵn

### Serial Tools
- `list_serial_ports()` - Liệt kê cổng COM
- `connect_device(port, baudrate=115200)` - Kết nối thiết bị
- `disconnect_device()` - Ngắt kết nối
- `send_command(command)` - Gửi lệnh tới thiết bị
- `get_device_status()` - Xem trạng thái

### Log Tools
- `get_recent_logs(count=100, filter="")` - Lấy log gần nhất
- `search_logs(query, regex=False)` - Tìm kiếm log
- `get_errors()` - Lấy tất cả lỗi
- `clear_log_buffer()` - Xóa buffer log

### Memory Tools
- `read_memory_hex(address, size)` - Đọc memory dạng hex dump

## 🔍 Resources

Bạn cũng có thể truy cập resources:

- `device://status` - Trạng thái thiết bị
- `device://logs/recent` - 100 log gần nhất
- `device://logs/errors` - Chỉ các lỗi
- `device://errors/registry` - Registry mã lỗi

## 🤖 Prompts

Sử dụng prompts cho AI debugging:

- `analyze_crash` - Phân tích crash
- `explain_error` - Giải thích mã lỗi
- `suggest_fix` - Gợi ý cách sửa
- `debug_session` - Bắt đầu debug session

## ⚠️ Troubleshooting

### Server không khởi động

1. Kiểm tra logs của Antigravity IDE
2. Thử chạy thủ công:
   ```bash
   cd d:\pos\embedded-debug-mcp
   python run_server.py
   ```
3. Kiểm tra dependencies:
   ```bash
   pip list | findstr "fastmcp pyserial pyyaml"
   ```

### Không thấy MCP tools

1. Đảm bảo server đã khởi động (xem trong MCP panel)
2. Thử reload Antigravity IDE
3. Kiểm tra `autoStart: true` trong mcp.json

### Không liệt kê được COM ports

1. Kiểm tra driver USB-to-Serial đã cài đặt
2. Xác nhận thiết bị đã cắm USB
3. Thử chạy script test: `python test_list_ports.py`

## 💡 Ví dụ workflow

### Debug một thiết bị POS

1. **Liệt kê ports**:
   ```
   Liệt kê các cổng COM hiện có bằng MCP server
   ```

2. **Kết nối**:
   ```
   Kết nối tới COM10 với baudrate 115200
   ```

3. **Theo dõi logs**:
   ```
   Lấy 100 dòng log gần nhất và tìm các lỗi
   ```

4. **Phân tích lỗi**:
   ```
   Giải thích mã lỗi E_B05 và gợi ý cách sửa
   ```

5. **Đọc memory**:
   ```
   Đọc 256 bytes từ địa chỉ 0x20000000
   ```

## 📞 Support

Nếu gặp vấn đề, kiểm tra:
- Logs trong Antigravity IDE Console
- File `config/error_codes.yaml` tồn tại
- Python version >= 3.11

---

**Lưu ý**: Server này được thiết kế đặc biệt cho Antigravity IDE và tương thích với tất cả MCP clients khác.
