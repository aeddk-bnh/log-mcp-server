# Các Cách Sử Dụng MCP Server

## 🎯 TL;DR
**KHÔNG**, MCP Server này **KHÔNG CHỈ** chạy với Claude Desktop!

Bạn có thể dùng theo **4 cách**:
1. ✅ **Claude Desktop** (có AI, dễ dùng)
2. ✅ **MCP Clients khác** (Cline, Zed, etc.)
3. ✅ **Python trực tiếp** (tự viết code)
4. ✅ **HTTP API** (kết nối từ bất kỳ ngôn ngữ nào)

---

## 1️⃣ Claude Desktop (Khuyến Nghị cho User)

### Ưu điểm:
- ✅ Có sẵn AI để phân tích
- ✅ Giao diện đẹp
- ✅ Không cần code
- ✅ Tự động gọi đúng tool

### Cách dùng:
Xem: `QUICKSTART.md` hoặc `HUONG_DAN_SU_DUNG.md`

---

## 2️⃣ MCP Clients Khác

### Cline (VSCode Extension)
```json
// settings.json trong VSCode
{
  "cline.mcpServers": {
    "embedded-debug": {
      "command": "python",
      "args": ["d:\\pos\\embedded-debug-mcp\\src\\embedded_debug_mcp\\server.py"]
    }
  }
}
```

### Zed Editor
```json
// settings.json
{
  "context_servers": {
    "embedded-debug": {
      "command": "python",
      "args": ["d:\\pos\\embedded-debug-mcp\\src\\embedded_debug_mcp\\server.py"]
    }
  }
}
```

---

## 3️⃣ Python Trực Tiếp (Developer)

### Cách 1: Gọi Tools Trực Tiếp

```python
import asyncio
from embedded_debug_mcp.server import create_server
from embedded_debug_mcp.tools import serial_tools, log_tools

async def my_debug_script():
    # Khởi tạo
    mcp = create_server()
    
    # Liệt kê cổng
    ports = await serial_tools.list_serial_ports.fn()
    print(ports)
    
    # Kết nối
    result = await serial_tools.connect_device.fn(
        port="COM3", 
        baudrate=115200
    )
    
    # Lấy log
    logs = await log_tools.get_recent_logs.fn(count=50)
    print(logs)

asyncio.run(my_debug_script())
```

**Chạy thử ngay:**
```bash
python standalone_example.py
```

### Cách 2: Dùng Singleton Trực Tiếp

```python
from embedded_debug_mcp.server import create_server
from embedded_debug_mcp import singleton

# Khởi tạo
create_server()

# Dùng services trực tiếp
status = singleton.serial_manager.get_status()
print(f"Connected: {status.connected}")

logs = singleton.log_buffer.get_recent(count=10)
for log in logs:
    print(f"{log.level}: {log.message}")

error = singleton.error_registry.get_error("E_B01")
print(f"{error.code}: {error.description}")
```

### Cách 3: Tích Hợp vào Ứng Dụng Của Bạn

```python
# your_app.py
import asyncio
from embedded_debug_mcp import singleton
from embedded_debug_mcp.server import create_server

class MyDebugger:
    def __init__(self):
        create_server()  # Khởi tạo MCP
    
    async def connect(self, port):
        success = await singleton.serial_manager.connect(port, 115200)
        return success
    
    async def read_logs(self):
        return singleton.log_buffer.get_recent(100)
    
    def search_errors(self):
        logs = singleton.log_buffer.get_recent(1000)
        return [log for log in logs if log.errors]

# Sử dụng
debugger = MyDebugger()
asyncio.run(debugger.connect("COM3"))
logs = debugger.read_logs()
```

---

## 4️⃣ HTTP API (Cho Các Ngôn Ngữ Khác)

Bạn có thể wrap MCP server thành HTTP API:

### Tạo API Wrapper

```python
# api_server.py
from fastapi import FastAPI
from embedded_debug_mcp.server import create_server
from embedded_debug_mcp.tools import serial_tools, log_tools
from embedded_debug_mcp import singleton

app = FastAPI()

# Khởi tạo MCP
create_server()

@app.get("/ports")
async def list_ports():
    return await serial_tools.list_serial_ports.fn()

@app.post("/connect")
async def connect(port: str, baudrate: int = 115200):
    return await serial_tools.connect_device.fn(port, baudrate)

@app.get("/logs")
async def get_logs(count: int = 50):
    return await log_tools.get_recent_logs.fn(count)

@app.get("/status")
async def status():
    return await serial_tools.get_device_status.fn()

# Chạy: uvicorn api_server:app --reload
```

Sau đó gọi từ **bất kỳ ngôn ngữ nào**:

```javascript
// JavaScript
const response = await fetch('http://localhost:8000/ports');
const ports = await response.json();
```

```csharp
// C#
var client = new HttpClient();
var response = await client.GetAsync("http://localhost:8000/logs?count=50");
var logs = await response.Content.ReadAsStringAsync();
```

```bash
# Bash/curl
curl http://localhost:8000/ports
curl -X POST http://localhost:8000/connect?port=COM3&baudrate=115200
```

---

## 📊 So Sánh Các Cách

| Cách | Ưu điểm | Nhược điểm | Dùng khi |
|------|---------|------------|----------|
| **Claude Desktop** | Có AI, dễ dùng | Cần cài Claude | Debug thủ công, phân tích |
| **MCP Client khác** | Tích hợp IDE | Phụ thuộc client | Làm việc trong IDE |
| **Python trực tiếp** | Linh hoạt 100% | Phải code | Automation, testing |
| **HTTP API** | Đa ngôn ngữ | Thêm layer | Tích hợp vào app khác |

---

## 🎯 Khi Nào Dùng Cách Nào?

### Dùng Claude Desktop nếu:
- ✅ Muốn AI giúp phân tích log/lỗi
- ✅ Debug thủ công, tương tác
- ✅ Không muốn code

### Dùng Python trực tiếp nếu:
- ✅ Viết automation script
- ✅ Testing/CI/CD
- ✅ Tích hợp vào tool của bạn
- ✅ Cần control hoàn toàn

### Dùng HTTP API nếu:
- ✅ Frontend (React, Vue, etc.)
- ✅ Mobile app
- ✅ Ngôn ngữ khác (C#, Java, etc.)

---

## 💡 Ví Dụ Thực Tế

### Ví Dụ 1: Automation Script
```python
# auto_test.py
import asyncio
from embedded_debug_mcp.server import create_server
from embedded_debug_mcp.tools import serial_tools, log_tools

async def auto_test():
    create_server()
    
    # Kết nối
    await serial_tools.connect_device.fn("COM3", 115200)
    
    # Gửi test commands
    await serial_tools.send_command.fn("test_start")
    await asyncio.sleep(5)
    
    # Lấy log
    logs = await log_tools.get_recent_logs.fn(count=100)
    
    # Kiểm tra lỗi
    errors = await log_tools.get_errors.fn()
    
    if errors["count"] > 0:
        print("❌ Test FAILED - có lỗi")
        return False
    else:
        print("✅ Test PASSED")
        return True

# Chạy trong CI/CD
asyncio.run(auto_test())
```

### Ví Dụ 2: Monitoring Dashboard
```python
# monitor.py
import time
from embedded_debug_mcp.server import create_server
from embedded_debug_mcp import singleton

create_server()

while True:
    # Lấy trạng thái
    status = singleton.serial_manager.get_status()
    
    # Lấy log errors
    logs = singleton.log_buffer.get_recent(100)
    errors = [log for log in logs if log.errors]
    
    # Hiển thị
    print(f"Connected: {status.connected} | Errors: {len(errors)}")
    
    time.sleep(1)
```

### Ví Dụ 3: Web Dashboard
```html
<!-- dashboard.html -->
<script>
async function updateStatus() {
    const response = await fetch('http://localhost:8000/status');
    const status = await response.json();
    document.getElementById('status').innerText = 
        status.connected ? '✅ Connected' : '❌ Disconnected';
}

setInterval(updateStatus, 1000);
</script>
```

---

## ✅ Kết Luận

**MCP Server là một framework đa năng!**

- 🔌 MCP Protocol = Chuẩn mở
- 🐍 Core = Python modules
- 🎯 Có thể dùng ở mọi nơi

**Bạn KHÔNG BỊ LIMITED bởi Claude Desktop!**

---

## 📚 Tài Liệu Tham Khảo

- `standalone_example.py` - Ví dụ chạy độc lập
- `demo.py` - Demo nhanh
- `QUICKSTART.md` - Hướng dẫn Claude Desktop
- `HUONG_DAN_SU_DUNG.md` - Hướng dẫn chi tiết
- `src/` - Source code để tích hợp

**Chạy thử ngay:**
```bash
python standalone_example.py
```
