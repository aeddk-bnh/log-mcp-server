# 🚀 ANTIGRAVITY IDE - QUICK START

## ⚡ Cài Đặt Nhanh (30 giây)

### 1. Mở Settings JSON
```
Ctrl + Shift + P  →  Preferences: Open User Settings (JSON)
```

### 2. Copy & Paste Config
```json
{
  "antigravity.mcpServers": {
    "embedded-debug": {
      "command": "python",
      "args": ["d:\\pos\\embedded-debug-mcp\\src\\embedded_debug_mcp\\server.py"]
    }
  }
}
```

**⚠️ Sửa đường dẫn cho đúng với máy bạn!**

### 3. Reload
```
Ctrl + Shift + P  →  Developer: Reload Window
```

### 4. Kiểm Tra
- Nhìn góc dưới phải: thấy 🔌 màu xanh ✅
- Nếu đỏ 🔴: xem logs → `Ctrl+Shift+U` → chọn "Antigravity MCP"

---

## 💬 Sử Dụng Ngay

### Mở Chat
```
Ctrl + Shift + A
```

### Thử Ngay:

```
Liệt kê các cổng COM hiện có
```

```
Kết nối với thiết bị ở COM10
```

```
Cho tôi xem log có lỗi
```

```
Giải thích mã lỗi E_B01
```

---

## 🎯 Commands Hữu Ích

| Phím Tắt | Lệnh |
|----------|------|
| `Ctrl+Shift+P` | Command Palette |
| `Ctrl+Shift+A` | Mở Chat |
| `Ctrl+Shift+U` | Xem Logs |
| `Ctrl+,` | Settings |

### MCP Commands (trong Command Palette):

- `MCP: Start Server` - Khởi động
- `MCP: Stop Server` - Dừng
- `MCP: Restart Server` - Khởi động lại
- `MCP: Show Server Status` - Xem trạng thái

---

## 🐛 Troubleshooting 1 Phút

### Server không chạy?

**Check Python:**
```powershell
python --version
# Cần >= 3.11
```

**Cài dependencies:**
```powershell
cd d:\pos\embedded-debug-mcp
pip install -e .
```

**Xem error log:**
```
Ctrl + Shift + U  →  chọn "Antigravity MCP"
```

### AI không thấy tools?

**Restart server:**
```
Ctrl + Shift + P  →  MCP: Restart Server
```

---

## 📝 File Tham Khảo

- `ANTIGRAVITY_GUIDE.md` - Hướng dẫn đầy đủ ⭐
- `antigravity-config-sample.json` - Config mẫu
- `QUICKSTART.md` - Quick start chung
- `HUONG_DAN_SU_DUNG.md` - Hướng dẫn chi tiết

---

## ✅ Checklist

- [ ] Python 3.11+ ✓
- [ ] `pip install -e .` ✓
- [ ] settings.json configured ✓
- [ ] Reload window ✓
- [ ] 🔌 màu xanh ✓
- [ ] Chat test: "liệt kê cổng COM" ✓

**Done? Bắt đầu debug! 🎉**
