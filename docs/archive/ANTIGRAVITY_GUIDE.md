# Hướng Dẫn Sử Dụng MCP Server Trên Antigravity IDE

## 🎯 Tổng Quan

Antigravity IDE hỗ trợ MCP (Model Context Protocol) tích hợp sẵn, cho phép bạn:
- ✅ Kết nối với MCP Server ngay trong IDE
- ✅ Sử dụng AI với context từ embedded device
- ✅ Debug trực tiếp trong chat với AI
- ✅ Không cần mở Claude Desktop riêng

---

## 📝 Bước 1: Cấu Hình MCP Server

### Cách 1: Thông Qua Settings UI (Khuyến Nghị)

1. **Mở Settings:**
   - Nhấn `Ctrl + ,` (hoặc `Cmd + ,` trên Mac)
   - Hoặc: Menu → File → Preferences → Settings

2. **Tìm MCP Settings:**
   - Gõ "MCP" vào ô tìm kiếm settings
   - Hoặc tìm phần "Antigravity" → "MCP Servers"

3. **Thêm Server:**
   - Click "Edit in settings.json"
   - Hoặc click "Add MCP Server"

### Cách 2: Chỉnh Sửa settings.json Trực Tiếp

1. **Mở Command Palette:**
   ```
   Ctrl + Shift + P (Windows/Linux)
   Cmd + Shift + P (Mac)
   ```

2. **Gõ và chọn:**
   ```
   Preferences: Open User Settings (JSON)
   ```

3. **Thêm cấu hình MCP:**
   ```json
   {
     "antigravity.mcpServers": {
       "embedded-debug": {
         "command": "python",
         "args": [
           "d:\\pos\\embedded-debug-mcp\\src\\embedded_debug_mcp\\server.py"
         ],
         "description": "Embedded Device Debug Server",
         "autoStart": true
       }
     }
   }
   ```

   **Lưu ý:** 
   - Thay đường dẫn `d:\\pos\\embedded-debug-mcp\\` bằng đường dẫn thực tế
   - Trên Windows dùng `\\` hoặc `/`
   - Trên Mac/Linux dùng `/`

4. **Lưu file** (`Ctrl + S`)

---

## 🔌 Bước 2: Khởi Động MCP Server

### Tự Động (autoStart: true)
Server sẽ tự động khởi động khi mở IDE.

### Thủ Công
1. **Mở Command Palette** (`Ctrl + Shift + P`)
2. **Gõ:** `MCP: Start Server`
3. **Chọn:** `embedded-debug`

---

## ✅ Bước 3: Kiểm Tra Kết Nối

### Cách 1: Qua Status Bar
- Nhìn góc dưới bên phải IDE
- Thấy biểu tượng 🔌 hoặc "MCP"
- Click vào để xem danh sách servers
- ✅ Màu xanh = Connected
- 🔴 Màu đỏ = Disconnected

### Cách 2: Qua Command Palette
1. `Ctrl + Shift + P`
2. Gõ: `MCP: Show Server Status`
3. Xem danh sách servers và trạng thái

### Cách 3: Kiểm Tra Logs
1. **Mở Output Panel:**
   ```
   Ctrl + Shift + U (hoặc View → Output)
   ```

2. **Chọn dropdown:** "Antigravity MCP"

3. **Xem logs:**
   ```
   [embedded-debug] Server started
   [embedded-debug] Tools: 9 registered
   [embedded-debug] Resources: 4 registered
   [embedded-debug] Ready
   ```

---

## 💬 Bước 4: Sử Dụng Trong Chat

### Mở Antigravity Chat
- Nhấn `Ctrl + Shift + A` (hoặc `Cmd + Shift + A`)
- Hoặc: Click vào biểu tượng AI ở sidebar

### Sử Dụng Tools

Trong chat, AI sẽ **tự động** có quyền truy cập vào các tools của MCP server.

#### Ví Dụ 1: Liệt Kê Cổng COM
**Bạn hỏi:**
```
Hãy liệt kê các cổng COM hiện có trên máy tôi
```

**AI sẽ:**
1. Tự động gọi tool `list_serial_ports`
2. Hiển thị kết quả:
   ```
   Có 2 cổng COM:
   - COM10: JLink CDC UART Port
   - COM4: USB-SERIAL CH340
   ```

#### Ví Dụ 2: Kết Nối Thiết Bị
**Bạn hỏi:**
```
Kết nối với thiết bị ở cổng COM10, baud rate 115200
```

**AI sẽ:**
1. Gọi `connect_device(port="COM10", baudrate=115200)`
2. Báo kết quả: ✅ "Đã kết nối thành công!"

#### Ví Dụ 3: Xem Log
**Bạn hỏi:**
```
Cho tôi xem các log có lỗi
```

**AI sẽ:**
1. Gọi `get_errors()`
2. Hiển thị và phân tích các log lỗi

#### Ví Dụ 4: Phân Tích Lỗi
**Bạn hỏi:**
```
Thiết bị báo lỗi E_B01, giải thích và gợi ý cách sửa
```

**AI sẽ:**
1. Dùng `explain_error` prompt
2. Tra cứu error registry
3. Đưa ra phân tích chi tiết
4. Gợi ý cách khắc phục

---

## 🎯 Workflow Thực Tế

### Scenario 1: Debug Thiết Bị Lỗi

1. **Kết nối:**
   ```
   Kết nối với thiết bị ở COM10
   ```

2. **Kiểm tra log:**
   ```
   Cho tôi xem 50 log gần nhất
   ```

3. **Tìm lỗi:**
   ```
   Tìm trong log các dòng có từ "timeout" hoặc "error"
   ```

4. **Phân tích:**
   ```
   Phân tích các lỗi này và cho tôi biết nguyên nhân có thể
   ```

5. **Sửa lỗi:**
   ```
   Gợi ý cách khắc phục các lỗi trên
   ```

### Scenario 2: Monitor Real-time

**Trong chat:**
```
Hãy theo dõi log của thiết bị và báo cho tôi nếu có lỗi mới
```

**AI sẽ định kỳ check và cảnh báo:**
```
⚠️ Phát hiện lỗi mới: E_NET01
📊 Tổng: 3 lỗi trong 5 phút qua
```

### Scenario 3: Memory Dump

**Bạn hỏi:**
```
Đọc 256 byte từ địa chỉ 0x20000000 và phân tích xem có gì bất thường
```

**AI sẽ:**
1. Gọi `read_memory_hex`
2. Hiển thị hex dump
3. Phân tích pattern
4. Chỉ ra vấn đề nếu có

---

## 🔧 Tính Năng Nâng Cao

### 1. Context Menu Integration

**Click phải vào file log → "Analyze with Embedded Debugger"**

AI sẽ tự động:
- Parse file log
- Tìm error codes
- Tra cứu trong registry
- Đưa ra phân tích

### 2. Inline Suggestions

Khi viết code xử lý serial/log, AI sẽ suggest dựa trên:
- Error codes từ registry
- Log patterns đã thấy
- Best practices

### 3. Quick Actions

**Trong chat, dùng slash commands:**
```
/debug-status      # Kiểm tra trạng thái nhanh
/debug-errors      # Xem tất cả lỗi
/debug-connect     # Tự động tìm và kết nối thiết bị
```

---

## ⚙️ Cấu Hình Nâng Cao

### Tùy Chỉnh Environment Variables

```json
{
  "antigravity.mcpServers": {
    "embedded-debug": {
      "command": "python",
      "args": ["d:\\pos\\embedded-debug-mcp\\src\\embedded_debug_mcp\\server.py"],
      "env": {
        "ERROR_CONFIG": "d:\\pos\\config\\custom_errors.yaml",
        "LOG_LEVEL": "DEBUG"
      }
    }
  }
}
```

### Multiple Servers

Bạn có thể chạy nhiều servers cho các thiết bị khác nhau:

```json
{
  "antigravity.mcpServers": {
    "device-1": {
      "command": "python",
      "args": ["d:\\pos\\embedded-debug-mcp\\src\\embedded_debug_mcp\\server.py"],
      "env": {
        "DEVICE_ID": "1"
      }
    },
    "device-2": {
      "command": "python",
      "args": ["d:\\pos\\embedded-debug-mcp\\src\\embedded_debug_mcp\\server.py"],
      "env": {
        "DEVICE_ID": "2"
      }
    }
  }
}
```

---

## 🐛 Xử Lý Sự Cố

### Lỗi: Server Không Khởi Động

**Kiểm tra:**
1. **Output logs:**
   - `Ctrl + Shift + U`
   - Chọn "Antigravity MCP"
   - Xem lỗi chi tiết

2. **Python có đúng không:**
   ```powershell
   python --version
   # Cần >= 3.11
   ```

3. **Dependencies đã cài:**
   ```powershell
   cd d:\pos\embedded-debug-mcp
   pip install -e .
   ```

4. **Đường dẫn đúng chưa:**
   - Kiểm tra `settings.json`
   - Đảm bảo đường dẫn đến `server.py` chính xác

### Lỗi: AI Không Thấy Tools

**Thử:**
1. **Restart server:**
   - `Ctrl + Shift + P`
   - `MCP: Restart Server`
   - Chọn `embedded-debug`

2. **Reload Window:**
   - `Ctrl + Shift + P`
   - `Developer: Reload Window`

3. **Kiểm tra logs:**
   - Xem có dòng "Tools: 9 registered" không

### Lỗi: Kết Nối Thiết Bị Thất Bại

**Debug trong chat:**
```
Liệt kê các cổng COM và thử kết nối từng cái một
```

AI sẽ tự động troubleshoot.

---

## 💡 Tips & Tricks

### 1. Keybindings Tùy Chỉnh

Thêm vào `keybindings.json`:

```json
[
  {
    "key": "ctrl+shift+d",
    "command": "antigravity.chat.sendMessage",
    "args": {
      "message": "Kiểm tra trạng thái thiết bị"
    }
  },
  {
    "key": "ctrl+shift+e",
    "command": "antigravity.chat.sendMessage",
    "args": {
      "message": "Hiển thị các lỗi gần nhất"
    }
  }
]
```

### 2. Snippets

Tạo file `.vscode/embedded-debug.code-snippets`:

```json
{
  "Ask Debug Status": {
    "prefix": "debug-status",
    "body": [
      "Kiểm tra trạng thái thiết bị embedded"
    ]
  },
  "Get Errors": {
    "prefix": "debug-errors",
    "body": [
      "Hiển thị tất cả log có lỗi từ thiết bị"
    ]
  }
}
```

### 3. Tasks Integration

Tạo `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Debug Server",
      "type": "shell",
      "command": "python",
      "args": [
        "src/embedded_debug_mcp/server.py"
      ],
      "isBackground": true,
      "problemMatcher": []
    }
  ]
}
```

---

## 📚 Tham Khảo Nhanh

### Commands

| Command | Mô Tả |
|---------|-------|
| `MCP: Start Server` | Khởi động server |
| `MCP: Stop Server` | Dừng server |
| `MCP: Restart Server` | Khởi động lại |
| `MCP: Show Server Status` | Xem trạng thái |
| `MCP: Show Logs` | Xem logs |

### Đường Dẫn Config

| OS | Đường Dẫn |
|----|-----------|
| Windows | `%APPDATA%\Code\User\settings.json` |
| Mac | `~/Library/Application Support/Code/User/settings.json` |
| Linux | `~/.config/Code/User/settings.json` |

### Chat Shortcuts

| Phrase | AI Action |
|--------|-----------|
| "liệt kê cổng" | Gọi `list_serial_ports` |
| "kết nối COM3" | Gọi `connect_device` |
| "xem log lỗi" | Gọi `get_errors` |
| "giải thích E_B01" | Dùng `explain_error` |

---

## ✅ Checklist Cài Đặt

- [ ] Python 3.11+ đã cài
- [ ] MCP Server dependencies đã cài (`pip install -e .`)
- [ ] `settings.json` đã cấu hình đúng
- [ ] Server khởi động thành công (xem logs)
- [ ] Biểu tượng 🔌 hiển thị màu xanh
- [ ] Thử command đầu tiên trong chat: "liệt kê cổng COM"

---

## 🎉 Kết Luận

Với Antigravity IDE, bạn có:
- ✅ AI debug assistant tích hợp sẵn
- ✅ Truy cập trực tiếp vào thiết bị
- ✅ Không cần chuyển qua lại giữa các app
- ✅ Workflow mượt mà hơn

**Bắt đầu debug ngay trong IDE! 🚀**

---

**Có vấn đề? Hỏi trực tiếp trong chat:**
```
@embedded-debug Tôi gặp vấn đề khi kết nối thiết bị, giúp tôi debug
```
