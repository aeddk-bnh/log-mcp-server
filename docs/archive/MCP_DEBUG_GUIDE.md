# 🔍 DEBUG: MCP Server Connection Issue

## ❌ Vấn đề hiện tại

Sau khi restart IDE và chạy MCP server, vẫn thấy lỗi:
```
Error: server name embedded-debug not found
```

## 📊 Phân tích

### ✅ Đã làm đúng:
- Config `mcp.json` đúng format và vị trí
- `autoStart: true` đã được set
- Đường dẫn `run_server.py` chính xác
- IDE đã được restart

### ❓ Có thể là:
1. MCP server chưa kịp khởi động (cần thời gian)
2. Server start nhưng gặp lỗi (check logs)
3. Antigravity IDE chưa hỗ trợ MCP đầy đủ
4. Server đang chạy ở chế độ standalone, chưa integrate với IDE

## 🔍 Các bước debug

### Bước 1: Kiểm tra MCP Panel trong IDE

**Làm thế nào:**
```
1. Mở menu View → tìm "MCP" hoặc "MCP Servers"
2. Nếu không có → IDE có thể chưa hỗ trợ MCP UI
3. Nếu có → xem danh sách servers và status
```

**Kết quả mong đợi:**
```
✅ MCP Servers Panel
   └─ embedded-debug [Running]
      ├─ Tools: 10
      ├─ Resources: 4
      └─ Prompts: 4
```

---

### Bước 2: Kiểm tra IDE Console/Output

**Làm thế nào:**
```
1. Mở Developer Console/Output panel
2. Tìm messages liên quan "MCP" hoặc "embedded-debug"
3. Xem có error messages không
```

**Tìm kiếm:**
- `"Starting MCP server"`
- `"embedded-debug"`
- `"Error loading server"`
- `"Failed to start"`

---

### Bước 3: Kiểm tra server có chạy không

**Mở Task Manager** (Ctrl+Shift+Esc):
```
1. Tab "Details"
2. Tìm process "python.exe"
3. Xem command line có chứa "run_server.py" không
```

**Hoặc dùng PowerShell:**
```powershell
Get-Process python | Where-Object {$_.CommandLine -like '*run_server.py*'}
```

**Nếu thấy process → Server đang chạy**
**Nếu không → Server chưa start**

---

### Bước 4: Check logs của MCP server

**Nếu server đang chạy**, có thể có log file. Tìm ở:
```
- C:\Users\Lenovo\AppData\Local\Antigravity\logs\
- C:\Users\Lenovo\.antigravity\logs\
- Hoặc trong IDE Output panel
```

---

### Bước 5: Thử chạy server thủ công để xem lỗi

**Mở terminal PowerShell:**
```powershell
cd d:\pos\embedded-debug-mcp
python run_server.py
```

**Giữ server chạy trong terminal này**

**Sau đó trong IDE, thử lại:**
- Tuy nhiên điều này cũng không hiệu quả vì server cần được start bởi IDE với stdio transport

---

## 💡 Workarounds

### Option 1: Verify Antigravity MCP Support

**Kiểm tra version Antigravity IDE:**

1. Help → About → xem version
2. Check documentation xem có hỗ trợ MCP Server không
3. MCP là tính năng mới, có thể cần version cụ thể

**Nếu không hỗ trợ:**
- Cập nhật lên version mới nhất
- Hoặc dùng cách khác (HTTP API, CLI, etc.)

---

### Option 2: Alternative - Sử dụng MCP Inspector

MCP có tool debug riêng: **MCP Inspector**

```bash
# Install MCP Inspector
npm install -g @modelcontextprotocol/inspector

# Run với server của bạn
mcp-inspector python d:\pos\embedded-debug-mcp\run_server.py
```

Tool này sẽ:
- Start server
- Cung cấp web UI để test tools
- Hiển thị logs và debug info

---

### Option 3: Direct Python Usage

Nếu MCP IDE integration không hoạt động, bạn vẫn có thể dùng server qua Python:

```python
# test_direct.py
import asyncio
from embedded_debug_mcp.tools.serial_tools import list_serial_ports

async def main():
    # Initialize
    from embedded_debug_mcp.singleton import init_globals
    init_globals(config_path="config/error_codes.yaml")
    
    # Call tools directly
    ports = await list_serial_ports()
    print(ports)

asyncio.run(main())
```

---

## 🎯 Action Plan

### Plan A: Nếu IDE hỗ trợ MCP

1. **Kiểm tra MCP panel** trong IDE
2. **Xem logs** để tìm lỗi cụ thể
3. **Fix lỗi** nếu có và restart
4. **Test lại** với `list_resources`

### Plan B: Nếu IDE chưa hỗ trợ đầy đủ

1. **Dùng MCP Inspector** để test server
2. **Hoặc gọi tools trực tiếp** qua Python scripts
3. **Hoặc đợi update IDE** hỗ trợ MCP tốt hơn

### Plan C: Hybrid approach

1. **Server chạy độc lập** để monitor device
2. **Scripts Python** để tương tác
3. **Export results** ra files để AI đọc và phân tích

---

## 📝 Temporary Solution

Trong khi chờ MCP IDE integration hoạt động, bạn có thể:

### 1. Chạy server trong terminal riêng

```powershell
cd d:\pos\embedded-debug-mcp
python run_server.py
```

Giữ terminal này mở.

### 2. Dùng scripts để tương tác

```bash
# List COM ports
python test_list_ports.py

# Get logs
python demo_get_logs.py

# Test all tools
python demo_mcp_tools.py
```

### 3. Tạo wrapper scripts cho các tasks thường dùng

Tôi có thể tạo các scripts tiện ích:
- `connect_device.py` - Connect to device
- `get_logs.py` - Fetch and display logs
- `analyze_errors.py` - Analyze error codes
- `monitor.py` - Real-time monitoring

---

## ❓ Câu hỏi cần trả lời

Để tôi giúp debug tốt hơn, bạn có thể xác nhận:

1. **Antigravity IDE version** là gì?
2. **Có thấy MCP panel** trong View menu không?
3. **Output panel** có hiển thị gì về MCP không?
4. **Task Manager** có thấy python process với run_server.py không?
5. Bạn muốn **tiếp tục troubleshoot IDE integration** hay **dùng workaround** (scripts trực tiếp)?

---

## 🚀 Next Steps

**Immediate:**
1. Kiểm tra MCP panel trong IDE (nếu có)
2. Xem IDE output/console logs
3. Cho tôi biết kết quả để tôi guide tiếp

**Alternative:**
- Tôi tạo complete script suite để dùng MCP tools trực tiếp
- Không cần IDE integration, vẫn có đầy đủ features

---

**💡 Lưu ý:** MCP là protocol/spec mới, integration với IDE có thể cần:
- IDE phải có MCP client support
- Correct protocol version
- Proper stdio transport handling

Nếu Antigravity chưa hỗ trợ đầy đủ, workaround với scripts vẫn rất hiệu quả! 🎯
