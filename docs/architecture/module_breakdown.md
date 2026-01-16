# Module Breakdown: Embedded Debug MCP Server

**Version:** 1.0.0  
**Date:** 2026-01-15  
**Status:** DRAFT

---

## 1. Module Overview

This document decomposes the system into **8 independent modules** that can be implemented and tested in isolation.

---

## 2. Module Dependency Matrix

| Module | Depends On | Depended By |
|--------|------------|-------------|
| Error Registry | None | Log Parser, Debug Prompts, Device Resources |
| Log Buffer | None | Log Tools, Device Resources |
| Serial Manager | None | Serial Tools, Memory Tools, Device Resources |
| Log Parser | Error Registry | Log Tools |
| Serial Tools | Serial Manager | MCP Server |
| Log Tools | Log Parser, Log Buffer | MCP Server |
| Memory Tools | Serial Manager | MCP Server |
| Device Resources | Serial Manager, Log Buffer, Error Registry | MCP Server |
| Debug Prompts | Error Registry | MCP Server |
| MCP Server | All Tools, Resources, Prompts | None |

---

## 3. Implementation Order

**Phase 1: Foundation (No dependencies)**
1. Error Registry
2. Log Buffer
3. Serial Manager

**Phase 2: Core Services (Depends on Phase 1)**
4. Log Parser

**Phase 3: MCP Interface (Depends on Phase 1-2)**
5. Serial Tools
6. Log Tools
7. Memory Tools
8. Device Resources
9. Debug Prompts

**Phase 4: Integration (Depends on all)**
10. MCP Server

---

## 4. Module Specifications

### Module 1: Error Registry

**File**: `src/embedded_debug_mcp/error_registry.py`  
**Purpose**: Load, store, and query error code definitions  
**Dependencies**: None  
**Task File**: `implementation_task_1.md`

#### Responsibilities
- Load error codes from YAML configuration
- Provide error code lookup by code string
- Return error information (description, type, severity)
- Support querying by error type

#### Data Structures
```python
@dataclass
class ErrorInfo:
    code: str
    description: str
    error_type: str
    severity: str  # "info" | "warning" | "error" | "critical"
```

#### Public Interface
```python
class ErrorRegistry:
    def __init__(self, config_path: str):
        """Load error codes from YAML file"""
        
    def get_error(self, code: str) -> ErrorInfo | None:
        """Get error info by code"""
        
    def get_all(self) -> dict[str, ErrorInfo]:
        """Get all error codes"""
        
    def get_by_type(self, error_type: str) -> list[ErrorInfo]:
        """Get all errors of a specific type"""
```

#### Configuration Format
```yaml
errors:
  - code: E_B01
    description: Printer paper empty
    type: HW
    severity: warning
  - code: E_B02
    description: Printer overheat
    type: HW
    severity: error
```

#### Definition of Done
- [ ] Loads YAML configuration
- [ ] Returns correct ErrorInfo for valid codes
- [ ] Returns None for unknown codes
- [ ] Filters by error type correctly
- [ ] Unit tests pass (100% coverage)

---

### Module 2: Log Buffer

**File**: `src/embedded_debug_mcp/log_buffer.py`  
**Purpose**: Circular buffer for storing recent log entries  
**Dependencies**: None  
**Task File**: `implementation_task_2.md`

#### Responsibilities
- Store log entries in circular buffer (max size: 10000)
- Retrieve recent N entries
- Filter logs by tag, level, or text content
- Search logs using text or regex
- Clear buffer

#### Data Structures
```python
@dataclass
class LogEntry:
    timestamp: str  # ISO8601
    tag: str
    level: str  # "debug" | "info" | "warning" | "error"
    message: str
    raw: str
    errors: list[str]
```

#### Public Interface
```python
class LogBuffer:
    def __init__(self, max_size: int = 10000):
        """Initialize circular buffer"""
        
    def add(self, entry: LogEntry) -> None:
        """Add log entry to buffer"""
        
    def get_recent(self, count: int = 100, filter_fn: Callable | None = None) -> list[LogEntry]:
        """Get recent N entries with optional filter"""
        
    def search(self, query: str, regex: bool = False) -> list[LogEntry]:
        """Search logs by text or regex pattern"""
        
    def clear(self) -> None:
        """Clear all entries"""
        
    def __len__(self) -> int:
        """Return number of entries"""
```

#### Definition of Done
- [ ] Circular buffer works correctly (old entries evicted)
- [ ] Filtering by custom function works
- [ ] Text search works
- [ ] Regex search works
- [ ] Unit tests pass (100% coverage)

---

### Module 3: Serial Manager

**File**: `src/embedded_debug_mcp/serial_manager.py`  
**Purpose**: Manage serial port connections and communication  
**Dependencies**: `pyserial-asyncio`  
**Task File**: `implementation_task_3.md`

#### Responsibilities
- List available serial ports
- Connect to device via serial port
- Disconnect from device
- Send commands to device
- Read data asynchronously
- Track connection status

#### Data Structures
```python
@dataclass
class PortInfo:
    device: str
    description: str
    hwid: str

@dataclass
class ConnectionStatus:
    connected: bool
    port: str | None
    baudrate: int | None
```

#### Public Interface
```python
class SerialManager:
    def __init__(self):
        """Initialize serial manager"""
        
    async def list_ports(self) -> list[PortInfo]:
        """List available serial ports"""
        
    async def connect(self, port: str, baudrate: int = 115200) -> bool:
        """Connect to serial port"""
        
    async def disconnect(self) -> bool:
        """Disconnect from serial port"""
        
    async def send_command(self, command: str) -> bool:
        """Send command to device"""
        
    async def read_line(self) -> str | None:
        """Read single line asynchronously"""
        
    def get_status(self) -> ConnectionStatus:
        """Get current connection status"""
```

#### Definition of Done
- [ ] Lists serial ports correctly
- [ ] Connects and disconnects properly
- [ ] Sends commands successfully
- [ ] Reads data asynchronously
- [ ] Handles connection errors gracefully
- [ ] Unit tests pass (mocked serial port)

---

### Module 4: Log Parser

**File**: `src/embedded_debug_mcp/log_parser.py`  
**Purpose**: Parse log lines and detect error codes  
**Dependencies**: Error Registry  
**Task File**: `implementation_task_4.md`

#### Responsibilities
- Parse log line in format `TAG: message`
- Detect error codes in message (pattern: `E_[A-Z0-9_]+`)
- Infer log level from message content
- Create LogEntry objects

#### Public Interface
```python
class LogParser:
    def __init__(self, error_registry: ErrorRegistry):
        """Initialize with error registry"""
        
    def parse_line(self, raw_line: str) -> LogEntry:
        """Parse raw log line into LogEntry"""
        
    def detect_errors(self, message: str) -> list[str]:
        """Detect error codes in message"""
        
    def infer_level(self, message: str, errors: list[str]) -> str:
        """Infer log level from content"""
```

#### Level Inference Rules
1. Contains error code → "error"
2. Contains "error" (case-insensitive) → "error"
3. Contains "warn" → "warning"
4. Default → "debug"

#### Definition of Done
- [ ] Parses `TAG: message` format correctly
- [ ] Detects all error code patterns
- [ ] Infers log levels correctly
- [ ] Handles malformed lines gracefully
- [ ] Unit tests pass (100% coverage)

---

### Module 5: Serial Tools

**File**: `src/embedded_debug_mcp/tools/serial_tools.py`  
**Purpose**: MCP tools for serial communication  
**Dependencies**: Serial Manager  
**Task File**: `implementation_task_5.md`

#### Responsibilities
- Implement `list_serial_ports` tool
- Implement `connect_device` tool
- Implement `disconnect_device` tool
- Implement `send_command` tool
- Implement `get_device_status` tool

#### MCP Tool Signatures
```python
@mcp.tool()
async def list_serial_ports() -> list[dict]:
    """List available serial ports"""

@mcp.tool()
async def connect_device(port: str, baudrate: int = 115200) -> dict:
    """Connect to device"""

@mcp.tool()
async def disconnect_device() -> dict:
    """Disconnect from device"""

@mcp.tool()
async def send_command(command: str) -> dict:
    """Send command to device"""

@mcp.tool()
async def get_device_status() -> dict:
    """Get device connection status"""
```

#### Definition of Done
- [ ] All 5 tools implemented
- [ ] Tools return correct MCP response format
- [ ] Error handling with meaningful messages
- [ ] Integration tests pass

---

### Module 6: Log Tools

**File**: `src/embedded_debug_mcp/tools/log_tools.py`  
**Purpose**: MCP tools for log retrieval and search  
**Dependencies**: Log Parser, Log Buffer  
**Task File**: `implementation_task_6.md`

#### Responsibilities
- Implement `get_recent_logs` tool
- Implement `search_logs` tool
- Implement `get_errors` tool
- Implement `clear_log_buffer` tool

#### MCP Tool Signatures
```python
@mcp.tool()
async def get_recent_logs(count: int = 100, filter: str | None = None) -> dict:
    """Get recent log entries"""

@mcp.tool()
async def search_logs(query: str, regex: bool = False) -> dict:
    """Search in log buffer"""

@mcp.tool()
async def get_errors(since: str | None = None) -> dict:
    """Get detected errors"""

@mcp.tool()
async def clear_log_buffer() -> dict:
    """Clear internal log buffer"""
```

#### Definition of Done
- [ ] All 4 tools implemented
- [ ] Filtering and search work correctly
- [ ] Error-only filtering works
- [ ] Integration tests pass

---

### Module 7: Memory Tools

**File**: `src/embedded_debug_mcp/tools/memory_tools.py`  
**Purpose**: MCP tools for memory inspection  
**Dependencies**: Serial Manager  
**Task File**: `implementation_task_7.md`

#### Responsibilities
- Implement `read_memory_hex` tool
- Format memory dump as hex with ASCII

#### MCP Tool Signatures
```python
@mcp.tool()
async def read_memory_hex(address: str, size: int) -> dict:
    """Read memory as hex dump"""
```

#### Memory Dump Format
```
00000000: 48 65 6c 6c 6f 20 57 6f  72 6c 64 21 00 00 00 00  |Hello World!....|
00000010: ...
```

#### Definition of Done
- [ ] Tool implemented
- [ ] Hex dump format correct
- [ ] Handles device command errors
- [ ] Integration tests pass

---

### Module 8: Device Resources

**File**: `src/embedded_debug_mcp/resources/device_resources.py`  
**Purpose**: MCP resources for device state  
**Dependencies**: Serial Manager, Log Buffer, Error Registry  
**Task File**: `implementation_task_8.md`

#### Responsibilities
- Implement `device://status` resource
- Implement `device://logs/recent` resource
- Implement `device://logs/errors` resource
- Implement `device://errors/registry` resource

#### MCP Resource Signatures
```python
@mcp.resource("device://status")
async def get_device_status_resource() -> str:
    """Get device connection status as JSON"""

@mcp.resource("device://logs/recent")
async def get_recent_logs_resource() -> str:
    """Get recent 100 logs as JSON"""

@mcp.resource("device://logs/errors")
async def get_error_logs_resource() -> str:
    """Get error logs only as JSON"""

@mcp.resource("device://errors/registry")
async def get_error_registry_resource() -> str:
    """Get all known error codes as JSON"""
```

#### Definition of Done
- [ ] All 4 resources implemented
- [ ] Resources return valid JSON
- [ ] Error logs filtered correctly
- [ ] Integration tests pass

---

### Module 9: Debug Prompts

**File**: `src/embedded_debug_mcp/prompts/debug_prompts.py`  
**Purpose**: MCP prompts for AI guidance  
**Dependencies**: Error Registry  
**Task File**: `implementation_task_9.md`

#### Responsibilities
- Implement `analyze_crash` prompt
- Implement `explain_error` prompt
- Implement `suggest_fix` prompt
- Implement `debug_session` prompt

#### MCP Prompt Signatures
```python
@mcp.prompt()
async def analyze_crash(logs: str, context: str) -> str:
    """Provide crash analysis guidance"""

@mcp.prompt()
async def explain_error(error_code: str) -> str:
    """Provide error code explanation"""

@mcp.prompt()
async def suggest_fix(error_code: str, logs: str) -> str:
    """Suggest fix for error"""

@mcp.prompt()
async def debug_session(issue_description: str) -> str:
    """Start guided debug session"""
```

#### Definition of Done
- [ ] All 4 prompts implemented
- [ ] Prompts provide clear guidance
- [ ] Error code lookup integrated
- [ ] Integration tests pass

---

### Module 10: MCP Server

**File**: `src/embedded_debug_mcp/server.py`  
**Purpose**: Main MCP server coordination  
**Dependencies**: All modules  
**Task File**: `implementation_task_10.md`

#### Responsibilities
- Initialize FastMCP server
- Register all tools, resources, prompts
- Coordinate service lifecycle
- Start async log reading task
- Handle graceful shutdown

#### Public Interface
```python
def create_server() -> FastMCP:
    """Create and configure MCP server"""

async def log_reader_task():
    """Background task to read and parse logs"""

async def main():
    """Main entry point"""
```

#### Definition of Done
- [ ] Server initializes all components
- [ ] All tools/resources/prompts registered
- [ ] Background log reading works
- [ ] Graceful shutdown implemented
- [ ] Integration tests pass
- [ ] End-to-end tests pass

---

## 5. File Permissions

Each implementation task has exclusive write permission to its assigned files:

| Task | Allowed to Create/Modify |
|------|--------------------------|
| implementation_task_1.md | `error_registry.py`, `config/error_codes.yaml` |
| implementation_task_2.md | `log_buffer.py` |
| implementation_task_3.md | `serial_manager.py` |
| implementation_task_4.md | `log_parser.py` |
| implementation_task_5.md | `tools/serial_tools.py` |
| implementation_task_6.md | `tools/log_tools.py` |
| implementation_task_7.md | `tools/memory_tools.py` |
| implementation_task_8.md | `resources/device_resources.py` |
| implementation_task_9.md | `prompts/debug_prompts.py` |
| implementation_task_10.md | `server.py`, `__init__.py`, `pyproject.toml`, `README.md` |

---

## 6. Testing Strategy

Each module has a corresponding testing task file:

| Module | Test File | Testing Task |
|--------|-----------|--------------|
| Error Registry | `tests/test_error_registry.py` | `testing_task_1.md` |
| Log Buffer | `tests/test_log_buffer.py` | `testing_task_2.md` |
| Serial Manager | `tests/test_serial_manager.py` | `testing_task_3.md` |
| Log Parser | `tests/test_log_parser.py` | `testing_task_4.md` |
| Serial Tools | `tests/test_serial_tools.py` | `testing_task_5.md` |
| Log Tools | `tests/test_log_tools.py` | `testing_task_6.md` |
| Memory Tools | `tests/test_memory_tools.py` | `testing_task_7.md` |
| Device Resources | `tests/test_device_resources.py` | `testing_task_8.md` |
| Debug Prompts | `tests/test_debug_prompts.py` | `testing_task_9.md` |
| MCP Server | `tests/test_integration.py` | `testing_task_10.md` |

---

**END OF DOCUMENT**
