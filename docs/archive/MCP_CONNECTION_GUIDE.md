# 🔍 Hướng Dẫn Kiểm Tra Kết Nối MCP Server

## ❓ Làm sao biết Agent đã dùng được MCP Server chưa?

### 📊 Các cách kiểm tra

---

## ✅ CÁCH 1: Kiểm tra trong Antigravity IDE UI

### Bước 1: Mở MCP Panel
1. Nhấn **View** → **MCP Servers** (hoặc tổ hợp phím tương ứng)
2. Hoặc mở **Command Palette** (Ctrl+Shift+P) → gõ "MCP"

### Bước 2: Xem status của servers
Trong MCP panel, bạn sẽ thấy:

```
✅ embedded-debug [Running]
   Tools: 10 available
   Resources: 4 available
   
❌ embedded-debug [Not Connected]
   Status: Failed to start
```

### Bước 3: Kiểm tra logs
- Click vào server name để xem logs chi tiết
- Xem có error messages không

---

## ✅ CÁCH 2: Yêu cầu Agent list MCP resources

Trong Antigravity chat, gõ:

```
Liệt kê tất cả resources từ MCP server embedded-debug
```

**Nếu thành công**, bạn sẽ thấy:
```
✅ Available resources:
  • device://status
  • device://logs/recent
  • device://logs/errors
  • device://errors/registry
```

**Nếu thất bại**, bạn sẽ thấy:
```
❌ Error: server name embedded-debug not found
```

---

## ✅ CÁCH 3: Yêu cầu Agent gọi MCP tool

Trong Antigravity chat, gõ:

```
Hãy dùng MCP server embedded-debug để liệt kê COM ports
```

**Nếu thành công**, sẽ gọi `list_serial_ports` và hiển thị kết quả.

**Nếu thất bại**, sẽ báo lỗi server không tìm thấy.

---

## ✅ CÁCH 4: Kiểm tra file config

### File: `C:\Users\Lenovo\AppData\Roaming\Antigravity\User\mcp.json`

Xem nội dung:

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

**Checklist:**
- ✅ `autoStart: true` - Server sẽ tự động start
- ✅ Đường dẫn `run_server.py` đúng
- ✅ Command `python` có trong PATH

---

## ✅ CÁCH 5: Test khởi động server thủ công

Mở terminal và chạy:

```bash
cd d:\pos\embedded-debug-mcp
python run_server.py
```

**Nếu thành công**, bạn sẽ thấy:

```
INFO - Initializing Embedded Debug MCP Server...
INFO - Serial tools registered
INFO - Log tools registered
INFO - Memory tools registered
INFO - Device resources registered
INFO - Debug prompts registered
INFO - MCP Server initialization complete
INFO - Starting MCP server 'embedded-debug' with transport 'stdio'
```

**Nếu lỗi**, sẽ hiển thị error message (thiếu dependencies, file không tìm thấy, etc.)

Nhấn **Ctrl+C** để dừng server.

---

## 🔧 CÁCH SỬA LỖI KẾT NỐI

### ❌ Lỗi 1: "server name embedded-debug not found"

**Nguyên nhân:** Antigravity IDE chưa load MCP config hoặc server chưa start

**Giải pháp:**
1. **Restart Antigravity IDE** (Đóng hoàn toàn và mở lại)
2. Đợi vài giây để MCP server khởi động
3. Thử lại

---

### ❌ Lỗi 2: Server không start (trong MCP panel)

**Nguyên nhân:** Có thể thiếu dependencies, đường dẫn sai, hoặc Python lỗi

**Giải pháp:**

**Bước 1:** Kiểm tra dependencies
```bash
cd d:\pos\embedded-debug-mcp
pip list | Select-String "fastmcp|pyserial|pyyaml"
```

Phải có:
- fastmcp 2.14.3
- pyserial 3.5
- PyYAML 6.0.3

Nếu thiếu:
```bash
pip install -r requirements.txt
```

**Bước 2:** Test chạy thủ công
```bash
python run_server.py
```

Xem error message và fix.

**Bước 3:** Restart IDE sau khi fix

---

### ❌ Lỗi 3: Tools không hoạt động

**Nguyên nhân:** Server đã connect nhưng tools lỗi

**Giải pháp:**

1. Xem logs trong MCP panel
2. Test tools bằng demo scripts:
   ```bash
   python test_list_ports.py
   python demo_mcp_tools.py
   ```
3. Fix lỗi trong code nếu có
4. Restart server trong IDE

---

## 📝 CHECKLIST ĐẦY ĐỦ

Sử dụng checklist này để troubleshoot:

```
☐ 1. Python 3.11+ đã cài đặt
     Kiểm tra: python --version

☐ 2. Dependencies đã cài đặt
     Kiểm tra: pip list | Select-String "fastmcp|pyserial|pyyaml"

☐ 3. Config file tồn tại và đúng
     File: C:\Users\Lenovo\AppData\Roaming\Antigravity\User\mcp.json
     Kiểm tra: autoStart: true, đường dẫn đúng

☐ 4. Server chạy được thủ công
     Kiểm tra: python run_server.py (không lỗi)

☐ 5. Antigravity IDE đã restart
     Sau khi thay đổi config, phải restart IDE

☐ 6. MCP panel hiển thị server
     View → MCP Servers → thấy "embedded-debug"

☐ 7. Server status = "Running"
     Trong MCP panel, status phải là Running

☐ 8. Tools/Resources available
     Click vào server → thấy danh sách tools và resources

☐ 9. Test gọi tool thành công
     Chat: "Liệt kê COM ports bằng MCP server"
     
☐ 10. Không có error trong logs
     Xem MCP server logs trong panel
```

Nếu tất cả đều ✅, server đã sẵn sàng!

---

## 🎯 Quick Test Command

Gõ vào Antigravity chat:

```
Liệt kê tất cả tools và resources của MCP server embedded-debug
```

**Kết quả mong đợi:**

```yaml
✅ MCP Server: embedded-debug

Tools (10):
  Serial:
    • list_serial_ports
    • connect_device
    • disconnect_device
    • send_command
    • get_device_status
    
  Logs:
    • get_recent_logs
    • search_logs
    • get_errors
    • clear_log_buffer
    
  Memory:
    • read_memory_hex

Resources (4):
  • device://status
  • device://logs/recent
  • device://logs/errors
  • device://errors/registry

Prompts (4):
  • analyze_crash
  • explain_error
  • suggest_fix
  • debug_session

Status: ✅ Connected and Ready
```

---

## 🆘 Nếu vẫn không hoạt động

### Option 1: Xem logs chi tiết

Trong Antigravity:
1. Mở **Developer Tools** (Help → Toggle Developer Tools)
2. Xem **Console** tab
3. Tìm error messages liên quan "embedded-debug" hoặc "MCP"

### Option 2: Restart lại hoàn toàn

1. Đóng hoàn toàn Antigravity IDE
2. Xóa cache nếu cần (tùy IDE)
3. Mở lại
4. Đợi 5-10 giây để server khởi động

### Option 3: Chạy server độc lập

Nếu IDE không tự động start được, bạn có thể:

1. Chạy server thủ công trong terminal riêng:
   ```bash
   cd d:\pos\embedded-debug-mcp
   python run_server.py
   ```

2. Trong mcp.json, thay đổi transport (nếu IDE hỗ trợ):
   ```json
   {
     "servers": {
       "embedded-debug": {
         "url": "http://localhost:8000",
         "transport": "http"
       }
     }
   }
   ```

---

## ✨ Dấu hiệu thành công

Khi MCP server đã connect thành công:

✅ **Trong MCP Panel:**
- Server name hiển thị với status "Running"
- Số lượng tools, resources, prompts được hiển thị

✅ **Trong Chat:**
- Agent có thể gọi tools và nhận kết quả
- Không có error "server not found"

✅ **Trong Logs:**
- Không có error messages
- Thấy "MCP Server initialization complete"

✅ **Khi test:**
- Demo scripts chạy thành công
- COM ports được liệt kê
- Logs được lấy và parse đúng

---

## 📚 Tài liệu hỗ trợ

- `QUICKSTART.md` - Hướng dẫn nhanh
- `MCP_READY_SUMMARY.md` - Tổng kết
- `ANTIGRAVITY_SETUP.md` - Setup chi tiết
- `test_list_ports.py` - Script test
- `demo_mcp_tools.py` - Demo tools

---

**💡 Tip:** Cách nhanh nhất để biết server đã sẵn sàng là gõ trong chat:

```
Dùng MCP server embedded-debug list COM ports
```

Nếu có kết quả → ✅ Đã connect!
Nếu báo lỗi → ❌ Chưa connect, xem hướng dẫn trên!
