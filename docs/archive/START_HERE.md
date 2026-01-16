# 🚀 EMBEDDED DEBUG MCP SERVER

> MCP Server for debugging embedded devices via serial communication

---

## ⚡ BẮT ĐẦU NHANH - CHỌN MỘT CÁCH

### 🎯 Bạn đang dùng gì?

#### 1️⃣ **Antigravity IDE** (Đang dùng) ⭐ RECOMMENDED
```
👉 Mở: ANTIGRAVITY_QUICKSTART.md
⏱️ Thời gian: 30 giây
```
**Bước nhanh:**
1. `Ctrl+Shift+P` → Open User Settings (JSON)
2. Copy config từ `antigravity-config-sample.json`
3. Reload window
4. Mở chat (`Ctrl+Shift+A`): "liệt kê cổng COM"

---

#### 2️⃣ **Claude Desktop**
```
👉 Mở: QUICKSTART.md
⏱️ Thời gian: 2 phút
```

---

#### 3️⃣ **Python Script** (Không cần AI)
```
👉 Chạy: python standalone_example.py
⏱️ Thời gian: 5 giây
```

---

## 📚 TẤT CẢ TÀI LIỆU

**Xem:** [DOCS_INDEX.md](./DOCS_INDEX.md) - Danh mục đầy đủ

### Quick Links:

| Tài Liệu | Cho Ai | Đọc Khi |
|----------|--------|---------|
| [ANTIGRAVITY_QUICKSTART.md](./ANTIGRAVITY_QUICKSTART.md) | Antigravity IDE user | ⭐ Bắt đầu ngay |
| [ANTIGRAVITY_WALKTHROUGH.md](./ANTIGRAVITY_WALKTHROUGH.md) | Antigravity IDE user | Cần hướng dẫn từng bước |
| [ANTIGRAVITY_GUIDE.md](./ANTIGRAVITY_GUIDE.md) | Antigravity IDE user | Cần chi tiết đầy đủ |
| [QUICKSTART.md](./QUICKSTART.md) | Claude Desktop user | Setup Claude |
| [HUONG_DAN_SU_DUNG.md](./HUONG_DAN_SU_DUNG.md) | Tất cả | Hướng dẫn chi tiết tiếng Việt |
| [USAGE_METHODS.md](./USAGE_METHODS.md) | Developer | So sánh các cách dùng |
| [README.md](./README.md) | Developer | English docs |

---

## 🎓 Demo & Examples

**Chạy ngay để kiểm tra:**

```bash
# 1. Test server hoạt động
python demo.py

# 2. Sử dụng độc lập (không cần AI)
python standalone_example.py

# 3. Ví dụ tích hợp vào POS app
python pos_integration_example.py
```

**Kết quả:**
- ✅ Server khởi tạo thành công
- ✅ Tìm thấy cổng COM
- ✅ Kết nối thiết bị
- ✅ Lấy log và error codes

---

## ⚙️ Requirements

- Python 3.11+
- Windows/Linux/Mac
- Serial device (optional for testing)

**Cài đặt:**
```bash
pip install -e .
```

---

## ✅ Kiểm Tra Nhanh

```bash
# 1. Python version
python --version
# → Python 3.13.3 ✓

# 2. Install
pip install -e .
# → Successfully installed ✓

# 3. Test
python demo.py
# → ✅ Server ready! ✓

# 4. Config (Antigravity)
# → Xem ANTIGRAVITY_QUICKSTART.md

# 5. Test trong chat
# → "liệt kê cổng COM" ✓
```

---

## 🎯 Tính Năng

### MCP Components
- **9 Tools**: Serial communication, log retrieval, memory inspection
- **4 Resources**: Device status, logs, errors, registry
- **4 Prompts**: Crash analysis, error explanation, fix suggestions, debug sessions

### Capabilities
- ✅ Serial port auto-detection
- ✅ Real-time log parsing
- ✅ Error code registry (23 codes)
- ✅ Memory hex dump
- ✅ AI-powered debugging
- ✅ Background log monitoring

---

## 📁 Project Structure

```
embedded-debug-mcp/
├── 📄 START_HERE.md                ⭐ You are here!
├── 📄 DOCS_INDEX.md                📚 All documentation
├── 📄 ANTIGRAVITY_QUICKSTART.md    🚀 30-second setup
│
├── 🐍 demo.py                      ✓ Quick test
├── 🐍 standalone_example.py        ✓ Standalone usage
├── 🐍 pos_integration_example.py   ✓ POS integration
│
├── src/                            💾 Source code
├── config/                         ⚙️ Configuration
├── tests/                          ✅ 113 tests
└── docs/                           📚 Documentation
```

---

## 🆘 Troubleshooting

### Server không chạy?
```bash
# Check Python
python --version  # Cần >= 3.11

# Install dependencies
pip install -e .

# Test
python demo.py
```

### Antigravity không thấy server?
1. Check `settings.json` config
2. `Ctrl+Shift+P` → Developer: Reload Window
3. Check logs: `Ctrl+Shift+U` → Antigravity MCP

### Cần help?
- **Quick**: [ANTIGRAVITY_QUICKSTART.md](./ANTIGRAVITY_QUICKSTART.md)
- **Detailed**: [ANTIGRAVITY_GUIDE.md](./ANTIGRAVITY_GUIDE.md)
- **All docs**: [DOCS_INDEX.md](./DOCS_INDEX.md)

---

## 🎉 Bắt Đầu Ngay!

### Antigravity IDE (30 giây):
```
1. Mở: ANTIGRAVITY_QUICKSTART.md
2. Copy config
3. Reload
4. Test: "liệt kê cổng COM"
```

### Claude Desktop (2 phút):
```
1. Mở: QUICKSTART.md
2. Follow hướng dẫn
3. Test trong Claude
```

### Standalone Python:
```bash
python standalone_example.py
```

---

**📚 Xem tất cả tài liệu:** [DOCS_INDEX.md](./DOCS_INDEX.md)

**🚀 Bắt đầu debug! 🎯**
