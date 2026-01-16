# 📚 TÀI LIỆU EMBEDDED DEBUG MCP SERVER

## 🎯 Bắt Đầu Nhanh - Chọn Theo Nhu Cầu

### 🚀 Dùng Antigravity IDE (Đang dùng)
👉 **[ANTIGRAVITY_QUICKSTART.md](./ANTIGRAVITY_QUICKSTART.md)** ⭐ BẮT ĐẦU TỪ ĐÂY!
- Cài đặt trong 30 giây
- Hướng dẫn từng bước
- Troubleshooting nhanh

### 🎬 Video Hướng Dẫn (Text-based)
👉 **[ANTIGRAVITY_WALKTHROUGH.md](./ANTIGRAVITY_WALKTHROUGH.md)**
- Timeline từng giây
- Screenshots mô tả
- Replay points

### 📖 Hướng Dẫn Đầy Đủ Antigravity
👉 **[ANTIGRAVITY_GUIDE.md](./ANTIGRAVITY_GUIDE.md)**
- Cấu hình chi tiết
- Tính năng nâng cao
- Tips & tricks
- Troubleshooting đầy đủ

---

## 💼 Dùng Claude Desktop
👉 **[QUICKSTART.md](./QUICKSTART.md)**
- Hướng dẫn nhanh Claude Desktop
- Cấu hình JSON
- Ví dụ sử dụng

👉 **[HUONG_DAN_SU_DUNG.md](./HUONG_DAN_SU_DUNG.md)**
- Hướng dẫn chi tiết tiếng Việt
- Workflow thực tế
- Xử lý sự cố

---

## 🔧 Dùng Trực Tiếp (Không cần AI client)
👉 **[USAGE_METHODS.md](./USAGE_METHODS.md)**
- Tất cả cách sử dụng
- Python standalone
- HTTP API wrapper
- Tích hợp vào app

---

## 💻 Tài Liệu Kỹ Thuật
👉 **[README.md](./README.md)**
- English documentation
- Architecture overview
- API reference

👉 **[docs/SPEC.md](./docs/SPEC.md)**
- Specification chi tiết
- System design
- Error codes

---

## 🎓 Examples & Demos

### Demo Scripts
| File | Mô Tả | Chạy |
|------|-------|------|
| `demo.py` | Kiểm tra server hoạt động | `python demo.py` |
| `standalone_example.py` | Sử dụng độc lập | `python standalone_example.py` |
| `pos_integration_example.py` | Tích hợp vào POS | `python pos_integration_example.py` |

### Config Samples
| File | Cho | Mô Tả |
|------|-----|-------|
| `antigravity-config-sample.json` | Antigravity IDE | Config mẫu với hướng dẫn |
| `claude_desktop_config.json` | Claude Desktop | (trong QUICKSTART.md) |

---

## 📁 Cấu Trúc Project

```
embedded-debug-mcp/
├── 📄 ANTIGRAVITY_QUICKSTART.md    ⭐ BẮT ĐẦU TỪ ĐÂY (Antigravity)
├── 📄 ANTIGRAVITY_WALKTHROUGH.md   🎬 Video guide
├── 📄 ANTIGRAVITY_GUIDE.md         📖 Full guide
├── 📄 QUICKSTART.md                🚀 Cho Claude Desktop
├── 📄 HUONG_DAN_SU_DUNG.md         📚 Chi tiết tiếng Việt
├── 📄 USAGE_METHODS.md             🔧 Tất cả cách dùng
├── 📄 README.md                    🌐 English docs
│
├── 🐍 demo.py                      ✓ Test server
├── 🐍 standalone_example.py        ✓ Dùng độc lập
├── 🐍 pos_integration_example.py   ✓ Tích hợp POS
│
├── src/                            💾 Source code
│   └── embedded_debug_mcp/
│       ├── server.py               🚀 Main server
│       ├── singleton.py            🔹 Global state
│       ├── tools/                  🛠️ MCP tools
│       ├── resources/              📊 MCP resources
│       └── prompts/                💬 AI prompts
│
├── config/                         ⚙️ Configuration
│   └── error_codes.yaml            📋 Error definitions
│
├── tests/                          ✅ Test suite
│   └── test_*.py                   (113 tests pass)
│
└── docs/                           📚 Documentation
    ├── SPEC.md                     📄 Specification
    └── tasks/                      📋 Task files
```

---

## 🎯 Quick Links Theo Tình Huống

### Tôi muốn...

#### "...cài đặt ngay trong Antigravity IDE" ⭐
→ [ANTIGRAVITY_QUICKSTART.md](./ANTIGRAVITY_QUICKSTART.md)

#### "...xem video hướng dẫn từng bước"
→ [ANTIGRAVITY_WALKTHROUGH.md](./ANTIGRAVITY_WALKTHROUGH.md)

#### "...hiểu đầy đủ về Antigravity integration"
→ [ANTIGRAVITY_GUIDE.md](./ANTIGRAVITY_GUIDE.md)

#### "...dùng với Claude Desktop"
→ [QUICKSTART.md](./QUICKSTART.md)

#### "...dùng trong code Python của tôi"
→ [USAGE_METHODS.md](./USAGE_METHODS.md) + `standalone_example.py`

#### "...tích hợp vào app POS"
→ `pos_integration_example.py`

#### "...hiểu kiến trúc hệ thống"
→ [README.md](./README.md) + [docs/SPEC.md](./docs/SPEC.md)

#### "...chạy tests"
→ `pytest -v` (113 tests)

---

## ⚡ Quick Commands

### Chạy Server Standalone
```bash
python src/embedded_debug_mcp/server.py
```

### Test Server
```bash
python demo.py
```

### Sử Dụng Độc Lập
```bash
python standalone_example.py
```

### Chạy Tests
```bash
pytest -v
```

### Cài Dependencies
```bash
pip install -e .
```

---

## 🆘 Troubleshooting Nhanh

### Server không khởi động?
1. Check Python: `python --version` (cần >= 3.11)
2. Cài dependencies: `pip install -e .`
3. Check config file: `config/error_codes.yaml`

### Antigravity không thấy server?
1. Check settings.json có đúng không
2. Reload window: `Ctrl+Shift+P` → Developer: Reload Window
3. Xem logs: `Ctrl+Shift+U` → Antigravity MCP

### AI không gọi được tools?
1. Restart server: `Ctrl+Shift+P` → MCP: Restart Server
2. Check logs xem có lỗi không
3. Thử lại command

---

## 📞 Support

### Tài liệu
- Xem các file `.md` tương ứng với nhu cầu
- Chạy `demo.py` để test

### Issues
- Check Troubleshooting section trong mỗi guide
- Xem logs: `Ctrl+Shift+U`
- Chạy tests: `pytest -v`

---

## ✅ Checklist Cài Đặt

- [ ] Python 3.11+ installed
- [ ] Dependencies installed (`pip install -e .`)
- [ ] Config file exists (`config/error_codes.yaml`)
- [ ] Demo runs successfully (`python demo.py`)
- [ ] MCP configured in IDE/Client
- [ ] Server shows green 🔌 status
- [ ] First command works

---

## 🎉 Bắt Đầu

**Antigravity IDE:**
1. Mở [ANTIGRAVITY_QUICKSTART.md](./ANTIGRAVITY_QUICKSTART.md)
2. Follow từng bước (30 giây)
3. Bắt đầu debug!

**Claude Desktop:**
1. Mở [QUICKSTART.md](./QUICKSTART.md)
2. Copy config
3. Restart Claude

**Python:**
1. `python standalone_example.py`
2. Xem code
3. Tích hợp vào app của bạn

---

**Chọn tài liệu phù hợp và bắt đầu! 🚀**
