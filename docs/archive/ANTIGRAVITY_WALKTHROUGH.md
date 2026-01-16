# 🎬 Video Walkthrough: Cài Đặt MCP trên Antigravity IDE

## ⏱️ Thời lượng: 2 phút

---

## 🎬 SCENE 1: Chuẩn Bị (15 giây)

### [00:00] Kiểm Tra Python
```powershell
# Mở terminal trong Antigravity (Ctrl + `)
python --version

# Kết quả mong đợi:
Python 3.13.3  ✓
```

### [00:05] Kiểm Tra Project
```powershell
cd d:\pos\embedded-debug-mcp
ls

# Thấy:
src/
config/
tests/
demo.py
```

### [00:10] Cài Dependencies (nếu chưa)
```powershell
pip install -e .

# Chờ 30 giây...
Successfully installed embedded-debug-mcp
```

---

## 🎬 SCENE 2: Cấu Hình IDE (30 giây)

### [00:45] Mở Settings JSON
```
1. Nhấn: Ctrl + Shift + P
2. Gõ: "open user settings json"
3. Enter
```

**Màn hình hiện:**
```json
{
  // Các settings hiện có...
}
```

### [00:55] Thêm Config

**Copy đoạn này vào cuối file (trước dấu `}` cuối):**
```json
,
"antigravity.mcpServers": {
  "embedded-debug": {
    "command": "python",
    "args": [
      "d:\\pos\\embedded-debug-mcp\\src\\embedded_debug_mcp\\server.py"
    ],
    "autoStart": true
  }
}
```

### [01:05] Lưu File
```
Ctrl + S
```

---

## 🎬 SCENE 3: Khởi Động (20 giây)

### [01:25] Reload Window
```
1. Nhấn: Ctrl + Shift + P
2. Gõ: "reload window"
3. Enter
```

**Màn hình sẽ refresh...**

### [01:35] Kiểm Tra Status

**Nhìn góc dưới bên phải:**
```
Bạn sẽ thấy: 🔌 embedded-debug [màu xanh]
```

**Nếu màu đỏ 🔴:**
```
Click vào → xem lỗi
Hoặc: Ctrl + Shift + U → chọn "Antigravity MCP"
```

---

## 🎬 SCENE 4: Test Thử (55 giây)

### [01:45] Mở Chat
```
Nhấn: Ctrl + Shift + A
```

**Màn hình hiện chat panel bên phải**

### [01:50] Test Command 1
**Gõ vào chat:**
```
Liệt kê các cổng COM hiện có
```

**Nhấn Enter, AI trả lời:**
```
✓ Tìm thấy 2 cổng COM:
- COM10: JLink CDC UART Port (COM10)
- COM4: USB-SERIAL CH340 (COM4)
```

### [02:00] Test Command 2
**Gõ:**
```
Kết nối với COM10
```

**AI trả lời:**
```
✓ Đã kết nối thành công với COM10 ở baud rate 115200
```

### [02:10] Test Command 3
**Gõ:**
```
Cho tôi xem 10 log gần nhất
```

**AI hiển thị log entries (hoặc báo "chưa có log")**

### [02:20] Test Command 4 - Prompt
**Gõ:**
```
Giải thích mã lỗi E_B01
```

**AI trả lời:**
```
E_B01: Printer paper empty
- Type: Hardware
- Severity: Warning
- Troubleshooting:
  1. Kiểm tra khay giấy
  2. Thay giấy mới
  3. Đảm bảo lắp đúng cách
```

---

## 🎬 SCENE 5: Advanced Usage (Bonus)

### [02:40] Xem Server Logs
```
1. Ctrl + Shift + U (mở Output)
2. Dropdown chọn: "Antigravity MCP"
3. Xem logs real-time
```

**Thấy:**
```
[embedded-debug] Server started
[embedded-debug] Tools: 9 registered
[embedded-debug] Resources: 4 registered
[embedded-debug] Connected to COM10
```

### [02:50] Restart Server
```
1. Ctrl + Shift + P
2. Gõ: "mcp restart"
3. Chọn: embedded-debug
```

**Server restart và reconnect tự động**

---

## 🎬 END SCREEN: Summary (10 giây)

### ✅ Hoàn Thành
```
Bạn đã:
✓ Cài đặt MCP Server
✓ Cấu hình Antigravity IDE
✓ Test thành công các lệnh
✓ Sẵn sàng debug thiết bị!
```

### 📚 Tài Liệu
```
- ANTIGRAVITY_GUIDE.md    → Hướng dẫn đầy đủ
- ANTIGRAVITY_QUICKSTART.md → Quick reference
- antigravity-config-sample.json → Config mẫu
```

### 🎯 Next Steps
```
Bắt đầu debug thiết bị thật:
1. Cắm thiết bị vào USB
2. Trong chat: "Kết nối với thiết bị"
3. "Cho tôi xem log"
4. "Phân tích các lỗi"
```

---

## 🔄 Replay Points

**Nếu bạn muốn xem lại:**

| Thời điểm | Nội dung |
|-----------|----------|
| 00:00 | Chuẩn bị & check Python |
| 00:45 | Cấu hình settings.json |
| 01:25 | Reload & kiểm tra |
| 01:45 | Test các commands |
| 02:40 | Advanced: logs & restart |

---

## 💡 Pro Tips

### Tip 1: Auto-Complete
Trong chat, gõ `@emb` và nhấn Tab → auto-complete `@embedded-debug`

### Tip 2: History
Nhấn ↑ trong chat để xem lại lệnh trước

### Tip 3: Multi-line
Nhấn `Shift + Enter` để xuống dòng trong chat (không gửi)

### Tip 4: Copy Response
Hover vào response của AI → thấy nút Copy

---

**🎉 Chúc mừng! Bạn đã setup xong! 🎉**

**Giờ bắt đầu debug thôi! 🚀**
