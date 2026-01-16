# ✅ HƯỚNG DẪN NHANH: Sử dụng MCP Server trong Antigravity IDE

## 🎯 TL;DR - Thực hiện ngay

### ✅ Xác nhận: Server đã sẵn sàng!

- ✅ Dependencies đã cài: `fastmcp`, `pyserial`, `pyyaml`
- ✅ Server test chạy thành công
- ✅ Config MCP đã thiết lập tại: `C:\Users\Lenovo\AppData\Roaming\Antigravity\User\mcp.json`
- ✅ 2 COM ports phát hiện: **COM10** (J-Link), **COM4** (CH340)

---

## 🚀 Cách sử dụng NGAY trong Antigravity

### **BƯỚC 1: Khởi động lại Antigravity IDE**

Server sẽ tự động start (do `autoStart: true`)

### **BƯỚC 2: Gõ lệnh vào Antigravity Chat**

#### Ví dụ 1: Liệt kê COM ports
```
Hãy dùng MCP server embedded-debug để liệt kê các cổng COM
```

Hoặc ngắn gọn hơn:
```
list com ports using mcp
```

#### Ví dụ 2: Kết nối thiết bị
```
Kết nối tới COM10 baudrate 115200 bằng MCP server
```

#### Ví dụ 3: Đọc logs
```
Lấy 50 dòng log gần nhất từ thiết bị
```

---

## 📋 Danh sách Tools MCP có sẵn

| Tool | Mô tả | Ví dụ sử dụng |
|------|-------|---------------|
| `list_serial_ports` | Liệt kê COM ports | "Liệt kê các cổng COM hiện có" |
| `connect_device` | Kết nối thiết bị | "Kết nối COM10 với baudrate 115200" |
| `disconnect_device` | Ngắt kết nối | "Ngắt kết nối thiết bị" |
| `send_command` | Gửi lệnh | "Gửi lệnh 'help' tới thiết bị" |
| `get_device_status` | Xem trạng thái | "Kiểm tra trạng thái kết nối" |
| `get_recent_logs` | Lấy logs gần đây | "Lấy 100 dòng log" |
| `search_logs` | Tìm kiếm log | "Tìm log có chứa 'error'" |
| `get_errors` | Lấy tất cả lỗi | "Lấy danh sách lỗi" |
| `read_memory_hex` | Đọc memory | "Đọc 256 bytes từ 0x20000000" |

---

## 🔍 Resources MCP

Resources là dữ liệu read-only, có thể truy cập như sau:

```
Hiển thị resource device://status
```

Hoặc:
```
Đọc logs từ resource device://logs/recent
```

| Resource URI | Nội dung |
|--------------|----------|
| `device://status` | Trạng thái kết nối hiện tại |
| `device://logs/recent` | 100 log entries gần nhất |
| `device://logs/errors` | Chỉ các lỗi |
| `device://errors/registry` | Registry mã lỗi |

---

## 🤖 AI Prompts cho Debugging

Các prompts này hướng dẫn AI phân tích và debug:

| Prompt | Mục đích | Cách dùng |
|--------|----------|-----------|
| `analyze_crash` | Phân tích crash | "Phân tích crash với logs này..." |
| `explain_error` | Giải thích mã lỗi | "Giải thích lỗi E_B05" |
| `suggest_fix` | Gợi ý sửa lỗi | "Gợi ý cách sửa lỗi payment timeout" |
| `debug_session` | Bắt đầu debug | "Bắt đầu debug session cho issue..." |

---

## 💡 Workflow ví dụ: Debug thiết bị POS

### Scenario: Thiết bị POS không in được

1. **Liệt kê ports**:
   ```
   Liệt kê COM ports bằng MCP server
   ```
   
2. **Kết nối thiết bị**:
   ```
   Kết nối COM10 baudrate 115200
   ```
   
3. **Kiểm tra trạng thái**:
   ```
   Xem trạng thái kết nối thiết bị
   ```
   
4. **Lấy logs**:
   ```
   Lấy 200 dòng log gần nhất
   ```
   
5. **Tìm lỗi in**:
   ```
   Tìm trong logs các lỗi liên quan tới printer
   ```
   
6. **Phân tích lỗi cụ thể**:
   ```
   Giải thích mã lỗi E_B05 (paper jam)
   ```
   
7. **Gửi lệnh test**:
   ```
   Gửi lệnh 'printer status' tới thiết bị
   ```
   
8. **Đọc memory printer**:
   ```
   Đọc 128 bytes từ địa chỉ printer buffer 0x20004000
   ```

---

## ⚡ Quick Commands

Copy-paste các lệnh này vào Antigravity chat:

### Khởi động nhanh
```
1. Liệt kê COM ports bằng MCP
2. Kết nối COM10 baudrate 115200
3. Lấy 100 dòng log gần nhất và hiển thị errors
```

### Debug nhanh
```
1. Lấy tất cả errors từ logs
2. Giải thích 3 lỗi phổ biến nhất
3. Gợi ý cách sửa
```

### Monitor thiết bị
```
1. Kiểm tra trạng thái kết nối
2. Lấy 50 logs mới nhất
3. Tìm các warning và errors
```

---

## 🛠️ Troubleshooting trong IDE

### Vấn đề: Không thấy MCP server

**Giải pháp**:
1. Mở Command Palette (Ctrl+Shift+P)
2. Gõ "MCP: Restart Servers"
3. Hoặc restart Antigravity IDE

### Vấn đề: Tools không hoạt động

**Kiểm tra**:
```
Kiểm tra MCP server status
```

**Nếu cần restart thủ công**:
- Mở terminal trong IDE
- Chạy: `python d:\pos\embedded-debug-mcp\run_server.py`

### Vấn đề: COM port không xuất hiện

**Test trực tiếp**:
```powershell
cd d:\pos\embedded-debug-mcp
python test_list_ports.py
```

---

## 📚 Tài liệu thêm

- **Chi tiết đầy đủ**: Xem `ANTIGRAVITY_SETUP.md`
- **Spec kỹ thuật**: Xem `docs/SPEC.md`
- **Architecture**: Xem `docs/architecture/`
- **Testing**: Xem `docs/testing_summary_*.md`

---

## ✨ Tính năng nổi bật

- ✅ **Auto-start**: Server tự động khởi động khi mở IDE
- ✅ **Real-time logs**: Tự động đọc và parse logs từ thiết bị
- ✅ **Error detection**: Tự động phát hiện mã lỗi trong logs
- ✅ **Memory inspection**: Đọc và format memory dạng hex dump
- ✅ **AI-powered**: Prompts hướng dẫn AI debug thông minh

---

**Bắt đầu ngay**: Gõ vào Antigravity chat:
```
Liệt kê COM ports bằng MCP server embedded-debug
```

🎉 Chúc debug vui vẻ!
