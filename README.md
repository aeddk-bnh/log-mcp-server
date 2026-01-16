# Embedded Debug MCP Server

**MCP Server chuyên dụng cho việc debug thiết bị nhúng qua giao thức Serial/UART.**

Cung cấp khả năng kết nối tự động, đọc log thời gian thực, phân tích mã lỗi và hỗ trợ debug thông qua AI Agent (Claude/Antigravity).

## 🚀 Tính Năng Chính

*   **Auto-Connect**: Tự động tìm và kết nối thiết bị Serial khi khởi động.
*   **Log Management**: Đọc, parse và lưu trữ log. Tự động ngắt nếu gặp lỗi spam.
*   **Error Registry**: Tra cứu mã lỗi (ví dụ: `E_B05`) kèm hướng dẫn sửa.
*   **MCP Tools**: Bộ công cụ đầy đủ để Agent tương tác với thiết bị (Gửi lệnh, đọc bộ nhớ...).
*   **AI Prompts**: Các mẫu prompt giúp Agent phân tích lỗi crash nhanh chóng.

## 📚 Tài Liệu Hướng Dẫn

*   👉 **[Hướng Dẫn Sử Dụng (User Guide)](docs/USER_GUIDE.md)**: Cách cài đặt, chạy server, xem log và troubleshooting.
*   👉 **[Hướng Dẫn Phát Triển (Developer Guide)](docs/DEVELOPER_GUIDE.md)**: Kiến trúc hệ thống, cách thêm Tool/Resource mới và chạy Test.

## ⚡ Quick Start

### 1. Cài đặt
```powershell
pip install .
```

### 2. Chạy Server
```powershell
# Cách đơn giản nhất (Auto-reload)
fastmcp dev .\run_server.py
```

### 3. Xem Log (Real-time)
Chạy file shortcut có sẵn ở thư mục gốc:
```powershell
.\monitor.bat
```

## 📂 Cấu Trúc Dự Án

```
.
├── src/                 # Source code chính
├── docs/                # Tài liệu hướng dẫn
├── examples/            # Code mẫu
├── scripts/             # Script tiện ích (Monitor, Inspect)
├── tests/               # Unit Tests
├── monitor.bat          # Shortcut xem log
└── pyproject.toml       # Cấu hình gói và dependencies
```

## 🤝 Contributing

Xem [Developer Guide](docs/DEVELOPER_GUIDE.md) để biết thêm chi tiết về cách đóng góp.

---
*Built with [FastMCP](https://github.com/jlowin/fastmcp) & [pySerial](https://github.com/pyserial/pyserial)*
