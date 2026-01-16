# SPECIFICATION: Embedded Debug MCP Server

**Version:** 1.0.0  
**Date:** 2026-01-13  
**Status:** APPROVED

---

## 1. Purpose & Scope

### 1.1 Purpose

This specification defines an **MCP (Model Context Protocol) Server** that enables AI assistants to interact with embedded devices for debugging and monitoring purposes via serial communication.

### 1.2 Scope

| In Scope | Out of Scope |
|----------|--------------|
| Serial (UART) communication with embedded devices | Ring buffer debugging |
| Log parsing and error code detection | Full GDB/JTAG debugging |
| Memory inspection | Real-time breakpoints |
| Error code registry and explanation | Code modification on device |

---

## 2. Definitions & Terminology

| Term | Definition |
|------|------------|
| **MCP** | Model Context Protocol - open standard for AI-tool integration |
| **Tool** | An action that AI can invoke via MCP |
| **Resource** | Read-only data exposed via MCP |
| **Prompt** | Template for guiding AI behavior |
| **Error Code** | Identifier for specific error conditions (e.g., E_B01, E_B05) |
| **Log Entry** | A single log output from the device in format `TAG: message` |

---

## 3. Roles

### 3.1 MCP Server

The software component that:
- Connects to embedded device via serial port
- Parses incoming log data
- Detects error codes
- Exposes tools, resources, and prompts to AI clients

### 3.2 AI Client

External AI assistant (e.g., Claude) that consumes the MCP server's capabilities.

### 3.3 Embedded Device

The target hardware (POS system) that outputs logs via UART.

---

## 4. Global Rules

### 4.1 Communication Protocol

| Rule ID | Rule |
|---------|------|
| R-001 | The server MUST communicate with devices via Serial (UART) |
| R-002 | The server MUST use 115200 baud rate as default |
| R-003 | The server MUST comply with MCP protocol specification |

### 4.2 Log Processing

| Rule ID | Rule |
|---------|------|
| R-004 | The server MUST parse logs in format: `TAG: message` |
| R-005 | The server MUST detect error codes matching pattern `E_[A-Z0-9_]+` |
| R-006 | The server MUST maintain a log buffer for recent entries |

### 4.3 Error Registry

| Rule ID | Rule |
|---------|------|
| R-007 | The server MUST include a registry of known error codes |
| R-008 | Error codes MUST be sourced from project's `error.h` file |

### 4.4 Performance

| Rule ID | Rule |
|---------|------|
| R-009 | Implementation MUST be optimized for performance |
| R-010 | Implementation MUST minimize complexity |

---

## 5. Technical Requirements

### 5.1 Implementation

| Req ID | Requirement |
|--------|-------------|
| T-001 | Implementation language: **Python 3.11+** |
| T-002 | MCP SDK: **mcp[cli] with FastMCP** |
| T-003 | Serial library: **pyserial-asyncio** |
| T-004 | Async framework: **asyncio** |

### 5.2 Dependencies

```
mcp[cli]>=1.0.0
pyserial-asyncio>=0.6
pydantic-settings>=2.0
structlog>=24.0
```

---

## 6. Functional Requirements

### 6.1 Serial Communication

| Req ID | Requirement |
|--------|-------------|
| F-001 | The server MUST list available serial ports |
| F-002 | The server MUST connect to a specified serial port |
| F-003 | The server MUST disconnect from serial port |
| F-004 | The server MUST read data from serial port asynchronously |
| F-005 | The server MUST send commands to serial port |

### 6.2 Log Management

| Req ID | Requirement |
|--------|-------------|
| F-006 | The server MUST capture incoming log data |
| F-007 | The server MUST parse log entries in format `TAG: message` |
| F-008 | The server MUST filter logs by tag, level, or content |
| F-009 | The server MUST search logs by text or regex pattern |

### 6.3 Error Detection

| Req ID | Requirement |
|--------|-------------|
| F-010 | The server MUST detect error codes in log output |
| F-011 | The server MUST categorize errors by ErrorType |
| F-012 | The server MUST provide error descriptions from registry |

### 6.4 Memory Inspection

| Req ID | Requirement |
|--------|-------------|
| F-013 | The server MUST support memory reading via device command |
| F-014 | Memory dump MUST be formatted as hex with ASCII |

---

## 7. MCP Interface Specification

### 7.1 Tools

| Tool Name | Description | Parameters |
|-----------|-------------|------------|
| `list_serial_ports` | List available COM ports | None |
| `connect_device` | Connect to device | `port: str`, `baudrate: int = 115200` |
| `disconnect_device` | Disconnect from device | None |
| `send_command` | Send command to device | `command: str` |
| `get_recent_logs` | Get recent log entries | `count: int = 100`, `filter: str = None` |
| `search_logs` | Search in log buffer | `query: str`, `regex: bool = False` |
| `get_errors` | Get detected errors | `since: str = None` |
| `read_memory_hex` | Read memory as hex dump | `address: str`, `size: int` |
| `get_device_status` | Get connection status | None |
| `clear_log_buffer` | Clear internal buffer | None |

### 7.2 Resources

| Resource URI | Description | MIME Type |
|--------------|-------------|-----------|
| `device://status` | Device connection status | `application/json` |
| `device://logs/recent` | Recent 100 logs | `application/json` |
| `device://logs/errors` | Error logs only | `application/json` |
| `device://errors/registry` | All known error codes | `application/json` |

### 7.3 Prompts

| Prompt Name | Description | Arguments |
|-------------|-------------|-----------|
| `analyze_crash` | Analyze crash from logs | `logs: str`, `context: str` |
| `explain_error` | Explain error code | `error_code: str` |
| `suggest_fix` | Suggest fix for error | `error_code: str`, `logs: str` |
| `debug_session` | Start debug session | `issue_description: str` |

---

## 8. Error Code Registry

### 8.1 Error Types

```
ERROR_TYPE_POS_IF          - POS interface errors
ERROR_TYPE_QR_IF           - QR reader interface errors
ERROR_TYPE_SERVER_IF       - Server interface errors
ERROR_TYPE_SERVER_PROCESSING - Server processing errors
ERROR_TYPE_QR_PROCESSING   - QR processing errors
ERROR_TYPE_PAYMENT_PROCESSING - Payment processing errors
ERROR_TYPE_TYPOGRAPHIC     - Typography/print errors
ERROR_TYPE_CONNECTION      - Connection errors
ERROR_TYPE_TELEGRAPHIC     - Telegraph errors
ERROR_TYPE_LOG             - Log errors
ERROR_TYPE_DOWNLOAD        - Download errors
ERROR_TYPE_MAINTENANCE     - Maintenance errors
ERROR_TYPE_HW              - Hardware errors
ERROR_TYPE_SERVER_TERMINAL_IF - Server terminal interface errors
ERROR_TYPE_PRINT           - Print errors
```

### 8.2 Printer Errors

| Code | Description | Type | Severity |
|------|-------------|------|----------|
| E_B01 | Printer paper empty | HW | warning |
| E_B02 | Printer overheat | HW | error |
| E_B03 | Cover open | HW | warning |
| E_B04 | Printer error | HW | error |
| E_B05 | Cutter error | HW | error |

### 8.3 QR Reader Errors

| Code | Description | Type | Severity |
|------|-------------|------|----------|
| E_AFE | QR Reader not connected | USB | error |
| E_AFF | QR Reader abnormal | USB | error |
| E_A01 | Read error | QR | warning |
| E_A02 | Security check failed | QR | error |

### 8.4 Network Errors

| Code | Description | Type | Severity |
|------|-------------|------|----------|
| E_10040002 | LAN disconnected | NETWORK | error |
| E_10040004 | LAN IP invalid/timeout | NETWORK | error |
| E_10040008 | Network error | NETWORK | error |

### 8.5 Memory Errors

| Code | Description | Type | Severity |
|------|-------------|------|----------|
| E_OUT_OF_MEMORY | Out of memory | MEMORY | critical |

### 8.6 USB Errors

| Code | Description | Type | Severity |
|------|-------------|------|----------|
| E_USB_FAILED | USB operation failed | USB | error |
| E_USB_DISCONNECTED | USB disconnected | USB | error |
| E_USB_DEV_TIMEOUT | USB device timeout | USB | error |

### 8.7 POS Errors

| Code | Description | Type | Severity |
|------|-------------|------|----------|
| E_POS_PROCESSING | POS processing | POS | info |
| E_POS_TIME_OUT | POS timeout | POS | error |
| E_POS_INTERRUPTED | POS interrupted | POS | warning |

### 8.8 QR Processing Errors

| Code | Description | Type | Severity |
|------|-------------|------|----------|
| E_QR_READING | Reading in progress | QR | info |
| E_QR_DEVICE | Device error | QR | error |
| E_QR_ECC | ECC error | QR | error |
| E_QR_TIMEOUT | Timeout | QR | error |

---

## 9. Log Format Specification

### 9.1 Device Output Format

```
TAG: message\r\n
```

### 9.2 Parsed Log Entry Structure

```json
{
  "timestamp": "ISO8601 string (arrival time)",
  "tag": "string",
  "level": "debug|info|warning|error",
  "message": "string",
  "raw": "original line",
  "errors": ["array of detected error codes"]
}
```

### 9.3 Level Inference Rules

| Condition | Inferred Level |
|-----------|----------------|
| Contains `error` (case-insensitive) | error |
| Contains `E_` error code | error |
| Contains `warn` | warning |
| Default | debug |

---

## 10. Constraints

| ID | Constraint |
|----|------------|
| C-001 | Ring buffer debugging is EXCLUDED from scope |
| C-002 | Implementation MUST optimize for performance |
| C-003 | Implementation MUST minimize complexity |
| C-004 | Target platform: Windows |
| C-005 | Default baud rate: 115200 |

---

## 11. Non-Goals

| ID | Non-Goal |
|----|----------|
| NG-001 | Full debugger functionality (breakpoints, stepping) |
| NG-002 | Ring buffer inspection/debugging |
| NG-003 | Real-time memory modification |
| NG-004 | JTAG/SWD debugging |
| NG-005 | Device firmware update |

---

## 12. Project Structure

```
embedded-debug-mcp/
├── pyproject.toml
├── README.md
├── docs/
│   └── SPEC.md                 # This file
├── src/
│   └── embedded_debug_mcp/
│       ├── __init__.py
│       ├── server.py           # MCP Server entry point
│       ├── serial_manager.py   # Serial communication
│       ├── log_parser.py       # Log parsing logic
│       ├── log_buffer.py       # Circular log buffer
│       ├── error_registry.py   # Error code definitions
│       ├── tools/
│       │   ├── __init__.py
│       │   ├── serial_tools.py
│       │   ├── log_tools.py
│       │   └── memory_tools.py
│       ├── resources/
│       │   ├── __init__.py
│       │   └── device_resources.py
│       └── prompts/
│           ├── __init__.py
│           └── debug_prompts.py
├── config/
│   └── error_codes.yaml
└── tests/
    ├── test_serial.py
    ├── test_parser.py
    └── test_server.py
```

---

## 13. Open Issues

| ID | Issue | Status |
|----|-------|--------|
| O-001 | Command format for `send_command` | UNSPECIFIED - device-dependent |
| O-002 | Memory read protocol | UNSPECIFIED - device-dependent |
| O-003 | Log buffer size | UNSPECIFIED - implementation decision |

---

## 14. Traceability Appendix

| Spec Section | Source |
|--------------|--------|
| 1. Purpose & Scope | User: "Option A - Embedded Device Debugger MCP" (Step 5) |
| 4.1 R-001 (Serial) | User: "tôi muốn làm với serial (UART,...)" (Step 8) |
| 4.1 R-002 (115200) | User confirmed "đúng" for 115200 baud (Step 44) |
| 5.1 T-001 (Python) | User confirmed "đúng" for Python (Step 44) |
| 7.2, 7.3 (Resources, Prompts) | User confirmed "ok" (Step 44) |
| 8. Error Registry | Extracted from `error.h` in project |
| 10. C-001 (No ring buffer) | User: "trừ ringbuffer" (Step 8) |
| 10. C-002, C-003 (Performance) | User: "tối ưu về hiệu năng và độ phức tạp" (Step 8) |

---

## 15. Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0-draft | 2026-01-13 | Spec Author Agent | Initial draft |
| 1.0.0 | 2026-01-13 | Spec Author Agent | User confirmations incorporated |

---

**END OF SPECIFICATION**
