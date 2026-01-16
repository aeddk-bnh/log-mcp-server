# HƯỚNG DẪN SỬ DỤNG - Embedded Debug MCP Server

## 📋 Mục Lục
1. [Cài Đặt](#cài-đặt)
2. [Khởi Động Server](#khởi-động-server)
3. [Kết Nối với Claude Desktop](#kết-nối-với-claude-desktop)
4. [Sử Dụng Các Công Cụ](#sử-dụng-các-công-cụ)
5. [Ví Dụ Thực Tế](#ví-dụ-thực-tế)
6. [Xử Lý Sự Cố](#xử-lý-sự-cố)

---

## 📦 Cài Đặt

### Bước 1: Kiểm Tra Python
```powershell
# Kiểm tra phiên bản Python (cần >= 3.11)
python --version
```

### Bước 2: Cài Đặt Dependencies
```powershell
cd d:\pos\embedded-debug-mcp
pip install -e .
```

Hoặc chỉ cài các thư viện cần thiết:
```powershell
pip install -r requirements.txt
```

### Bước 3: Kiểm Tra Cấu Hình
Đảm bảo file `config/error_codes.yaml` tồn tại:
```powershell
ls config\error_codes.yaml
```

---

## 🚀 Khởi Động Server

### Cách 1: Chạy Trực Tiếp
```powershell
python src\embedded_debug_mcp\server.py
```

### Cách 2: Dùng Module
```powershell
python -m embedded_debug_mcp.server
```

### Cách 3: Dùng Script Đã Cài
```powershell
embedded-debug-mcp
```

**Kết quả mong đợi:**
```
MCP Server 'embedded-debug-mcp' initialized successfully
Tools: 9 | Resources: 4 | Prompts: 4
Background log reader started
Server ready for connections
```

---

## 🔌 Kết Nối với Claude Desktop

### Bước 1: Cấu Hình Claude Desktop

Mở file cấu hình của Claude Desktop:
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`

### Bước 2: Thêm MCP Server

Thêm cấu hình sau vào file JSON:

```json
{
  "mcpServers": {
    "embedded-debug": {
      "command": "python",
      "args": [
        "d:\\pos\\embedded-debug-mcp\\src\\embedded_debug_mcp\\server.py"
      ],
      "env": {}
    }
  }
}
```

**Hoặc nếu đã cài đặt:**
```json
{
  "mcpServers": {
    "embedded-debug": {
      "command": "embedded-debug-mcp"
    }
  }
}
```

### Bước 3: Khởi Động Lại Claude Desktop

Đóng hoàn toàn Claude Desktop và mở lại.

### Bước 4: Kiểm Tra Kết Nối

Trong Claude Desktop, bạn sẽ thấy biểu tượng 🔌 ở góc dưới bên phải.
Click vào đó và kiểm tra xem `embedded-debug` đã được kết nối chưa.

---

## 🛠️ Sử Dụng Các Công Cụ

### 1. Kết Nối Thiết Bị

#### Bước 1: Liệt Kê Các Cổng COM
Trong Claude Desktop, bạn hỏi:
```
Hãy liệt kê các cổng COM hiện có
```

Claude sẽ gọi tool `list_serial_ports` và hiển thị:
```
Available ports:
- COM3: USB Serial Port (VID:PID=1234:5678)
- COM5: Arduino Uno
```

#### Bước 2: Kết Nối Thiết Bị
```
Hãy kết nối với thiết bị ở cổng COM3, baud rate 115200
```

Claude sẽ gọi:
```python
connect_device(port="COM3", baudrate=115200)
```

#### Bước 3: Kiểm Tra Trạng Thái
```
Kiểm tra trạng thái kết nối thiết bị
```

Kết quả:
```json
{
  "connected": true,
  "port": "COM3",
  "baudrate": 115200
}
```

---

### 2. Đọc Log

#### Lấy Log Gần Nhất
```
Cho tôi xem 50 dòng log gần nhất
```

Claude gọi:
```python
get_recent_logs(count=50)
```

#### Lọc Log Theo Level
```
Cho tôi xem tất cả log có level là error
```

Claude gọi:
```python
get_recent_logs(count=100, filter="level:error")
```

#### Tìm Kiếm Log
```
Tìm trong log các dòng có từ "timeout"
```

Claude gọi:
```python
search_logs(query="timeout", regex=False)
```

#### Lấy Chỉ Log Error
```
Hiển thị tất cả log có mã lỗi
```

Claude gọi:
```python
get_errors()
```

---

### 3. Đọc Memory

```
Đọc 256 byte từ địa chỉ 0x2000 dưới dạng hex dump
```

Claude gọi:
```python
read_memory_hex(address="0x2000", size=256)
```

Kết quả:
```
00002000: 48 65 6c 6c 6f 20 57 6f 72 6c 64 00 00 00 00 00  |Hello World.....|
00002010: 41 42 43 44 45 46 47 48 49 4a 4b 4c 4d 4e 4f 50  |ABCDEFGHIJKLMNOP|
...
```

---

### 4. Gửi Lệnh

```
Gửi lệnh "RESET" đến thiết bị
```

Claude gọi:
```python
send_command(command="RESET")
```

---

### 5. Sử Dụng Resources (Truy Cập Dữ Liệu)

Resources cung cấp dữ liệu chỉ đọc về trạng thái thiết bị.

```
Cho tôi xem toàn bộ error registry
```

Claude sẽ đọc resource `device://errors/registry`:
```json
{
  "count": 15,
  "errors": {
    "E_B01": {
      "code": "E_B01",
      "description": "Printer paper empty",
      "error_type": "HW",
      "severity": "warning"
    },
    ...
  }
}
```

---

### 6. Sử Dụng Prompts (AI Debugging)

#### Phân Tích Crash
```
Hệ thống bị crash với log sau:
[ERROR] System fault at 0x1000
[ERROR] E_B05 detected
[ERROR] Stack overflow

Hãy phân tích nguyên nhân
```

Claude sẽ dùng prompt `analyze_crash` để cung cấp phân tích chi tiết.

#### Giải Thích Mã Lỗi
```
Giải thích mã lỗi E_B05
```

Claude dùng prompt `explain_error` để tra cứu và giải thích.

#### Gợi Ý Sửa Lỗi
```
Gợi ý cách sửa lỗi E_B05
```

Claude dùng prompt `suggest_fix`.

#### Bắt Đầu Debug Session
```
Hướng dẫn tôi debug từng bước, vấn đề là màn hình bị đơ
```

Claude dùng prompt `debug_session` để hướng dẫn từng bước.

---

## 🎯 Ví Dụ Thực Tế

### Ví Dụ 1: Debug Lỗi Printer

**Tình huống:** Máy in không hoạt động

**Bước 1: Kết nối**
```
Kết nối với thiết bị ở COM3
```

**Bước 2: Kiểm tra log**
```
Hiển thị các log error gần nhất
```

**Kết quả:**
```
[ERROR] E_B01: Paper empty detected
[WARN]  Printer offline
```

**Bước 3: Giải thích lỗi**
```
Giải thích mã lỗi E_B01
```

**Claude phản hồi:**
```
E_B01: Printer paper empty
- Type: Hardware
- Severity: Warning
- Hành động: Kiểm tra và thay giấy in
```

---

### Ví Dụ 2: Phân Tích Memory Leak

**Bước 1: Đọc stack pointer**
```
Đọc 128 byte từ địa chỉ 0x20000000
```

**Bước 2: Tìm pattern**
```
Tìm trong log các dòng chứa "malloc" hoặc "free"
```

**Bước 3: Phân tích**
```
Dựa vào log và memory dump, hãy phân tích xem có memory leak không
```

---

### Ví Dụ 3: Troubleshoot Network Error

**Bước 1: Lấy log network**
```
Lọc log có tag NETWORK
```

Claude gọi:
```python
get_recent_logs(count=200, filter="tag:NETWORK")
```

**Bước 2: Tìm error code**
```
Trong các log này có mã lỗi nào không?
```

**Bước 3: Debug**
```
Hướng dẫn tôi debug lỗi network này từng bước
```

---

## ⚠️ Xử Lý Sự Cố

### Lỗi: Server Không Khởi Động

**Triệu chứng:**
```
ModuleNotFoundError: No module named 'fastmcp'
```

**Giải pháp:**
```powershell
pip install fastmcp pyserial pyyaml
```

---

### Lỗi: Không Tìm Thấy Config File

**Triệu chứng:**
```
FileNotFoundError: config/error_codes.yaml
```

**Giải pháp:**
Tạo file `config/error_codes.yaml` với nội dung tối thiểu:
```yaml
errors: []
```

---

### Lỗi: Không Kết Nối Được Thiết Bị

**Triệu chứng:**
```json
{
  "success": false,
  "error": "Failed to connect to COM3"
}
```

**Kiểm tra:**
1. Thiết bị có được cắm và bật nguồn không?
2. Driver COM port đã cài đặt chưa?
3. Có ứng dụng nào khác đang dùng cổng COM đó không?

**Giải pháp:**
```powershell
# Kiểm tra các cổng khả dụng
# Trong Claude: "Liệt kê các cổng COM"

# Thử baud rate khác
# "Kết nối với COM3, baud rate 9600"
```

---

### Lỗi: Không Thấy Log

**Triệu chứng:** Log buffer luôn rỗng

**Kiểm tra:**
1. Thiết bị có thực sự gửi dữ liệu không?
2. Định dạng log có đúng `TAG: message` không?
3. Baud rate có đúng không?

**Giải pháp:**
```
# Kiểm tra trạng thái kết nối
Kiểm tra trạng thái thiết bị

# Gửi lệnh test
Gửi lệnh "status" đến thiết bị
```

---

### Lỗi: Claude Không Nhận Diện MCP Server

**Kiểm tra:**
1. File cấu hình `claude_desktop_config.json` có đúng không?
2. Đường dẫn tới server có chính xác không?
3. Đã khởi động lại Claude Desktop chưa?

**Giải pháp:**
```powershell
# Kiểm tra server chạy standalone
python src\embedded_debug_mcp\server.py

# Nếu OK, kiểm tra lại config file
notepad %APPDATA%\Claude\claude_desktop_config.json
```

---

## 📚 Tài Liệu Bổ Sung

- **Specification**: Xem `docs/SPEC.md` để hiểu chi tiết kiến trúc
- **Testing**: Chạy `pytest` để kiểm tra hệ thống
- **Source Code**: Tất cả code ở `src/embedded_debug_mcp/`

---

## 💡 Tips & Tricks

### 1. Tự Động Kết Nối
Bạn có thể cấu hình server tự động kết nối khi khởi động bằng cách chỉnh sửa `server.py`.

### 2. Custom Error Codes
Thêm error code của thiết bị vào `config/error_codes.yaml`:
```yaml
errors:
  - code: E_CUSTOM01
    description: Mô tả lỗi của bạn
    type: HW
    severity: error
```

### 3. Logging Level
Thay đổi logging level trong code để debug:
```python
logging.basicConfig(level=logging.DEBUG)
```

---

## ✅ Checklist Kiểm Tra

Trước khi bắt đầu debug:
- [ ] Python >= 3.11 đã cài
- [ ] Dependencies đã cài (`pip install -e .`)
- [ ] Config file tồn tại
- [ ] Server khởi động thành công
- [ ] Claude Desktop đã cấu hình MCP
- [ ] Thiết bị đã kết nối

Sau đó bạn có thể bắt đầu debug thoải mái trong Claude Desktop!

---

**Chúc bạn debug hiệu quả! 🚀**
