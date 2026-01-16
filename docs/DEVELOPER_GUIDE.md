# 🛠️ Embedded Debug MCP - Developer Guide

Tài liệu dành cho lập trình viên muốn mở rộng hoặc chỉnh sửa Source Code.

## 📂 Cấu Trúc Dự Án

```
.
├── src/
│   └── embedded_debug_mcp/
│       ├── server.py        # Entry point, định nghĩa MCP Server & Resources
│       ├── serial_manager.py# Quản lý kết nối Serial (Low-level)
│       ├── log_buffer.py    # Bộ nhớ đệm Log (Singleton)
│       ├── tasks.py         # Background Tasks (Log Reader)
│       ├── tools/           # Các MCP Tools (Log, Serial, Memory)
│       └── prompts/         # (Optional) Các mẫu câu hỏi cho AI
├── docs/                    # Tài liệu hướng dẫn
├── examples/                # Code mẫu & Demo scripts
├── scripts/                 # Các script tiện ích (Monitor, Inspect)
├── tests/                   # Unit Tests
└── monitor.bat              # Shortcut chạy log monitor
```

## 🏗️ Kiến Trúc

### Singleton Pattern
Để đảm bảo trạng thái nhất quán giữa Server và các Tool gọi hàm, hệ thống sử dụng **Singleton** cho các thành phần chính:
- `SerialManager` (Quản lý 1 kết nối duy nhất).
- `LogBuffer` (Bộ đệm log tập trung).
Được định nghĩa trong `src/.../singleton.py`.

### Background Task
- `log_reader_task` chạy trong `lifespan` của Server.
- Nhiệm vụ: Liên tục đọc từ Serial -> Parse -> Ghi vào LogBuffer và file `server.log`.
- Cơ chế bảo vệ: Tự động ngắt kết nối (Disconnect) nếu gặp lỗi đọc liên tiếp để tránh Spam Log.

## 🧪 Testing

Chạy các test case trong thư mục `tests/`:
```powershell
pytest tests/
```

## 📝 Quy Tắc Code (Contribution)

1.  **Logging**: Sử dụng `logging.getLogger(__name__)`. Tuyệt đối không dùng `print`.
2.  **Encoding**: Luôn sử dụng `utf-8` cho File I/O để tránh lỗi trên Windows.
3.  **Error Handling**: Các hàm giao tiếp phần cứng phải có try/catch và log lỗi cụ thể.

## 🚀 Release

1.  Cập nhật version trong `pyproject.toml`.
2.  Build package:
    ```powershell
    python -m build
    ```
