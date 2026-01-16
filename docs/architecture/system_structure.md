# System Architecture: Embedded Debug MCP Server

**Version:** 1.0.0  
**Date:** 2026-01-15  
**Status:** DRAFT

---

## 1. Overview

The Embedded Debug MCP Server is a Model Context Protocol (MCP) server that enables AI assistants to interact with embedded devices for debugging and monitoring purposes via serial communication.

## 2. Architecture Diagram

```mermaid
graph TB
    subgraph "AI Client Layer"
        AI["AI Assistant<br/>(Claude/GPT)"]
    end
    
    subgraph "MCP Server Layer"
        MCP["MCP Server<br/>(FastMCP)"]
        
        subgraph "Tool Handlers"
            ST["Serial Tools"]
            LT["Log Tools"]
            MT["Memory Tools"]
        end
        
        subgraph "Resource Providers"
            DR["Device Resources"]
        end
        
        subgraph "Prompt Templates"
            DP["Debug Prompts"]
        end
    end
    
    subgraph "Core Services"
        SM["Serial Manager"]
        LP["Log Parser"]
        LB["Log Buffer"]
        ER["Error Registry"]
    end
    
    subgraph "Device Layer"
        DEV["Embedded Device<br/>(UART/Serial)"]
    end
    
    AI <-->|MCP Protocol| MCP
    MCP --> ST
    MCP --> LT
    MCP --> MT
    MCP --> DR
    MCP --> DP
    
    ST --> SM
    LT --> LB
    LT --> LP
    MT --> SM
    DR --> SM
    DR --> LB
    DR --> ER
    
    LP --> ER
    LP --> LB
    SM <-->|Serial/UART| DEV
    
    style AI fill:#e1f5ff
    style MCP fill:#fff4e6
    style SM fill:#f3e5f5
    style LP fill:#f3e5f5
    style LB fill:#f3e5f5
    style ER fill:#f3e5f5
    style DEV fill:#e8f5e9
```

## 3. Layer Descriptions

### 3.1 AI Client Layer
- External AI assistants (Claude, GPT, etc.)
- Consumes MCP server capabilities via MCP protocol
- Invokes tools, accesses resources, uses prompts

### 3.2 MCP Server Layer
- **MCP Server**: Main entry point using FastMCP framework
- **Tool Handlers**: Implement MCP tools for serial, log, and memory operations
- **Resource Providers**: Expose read-only resources (device status, logs, errors)
- **Prompt Templates**: Provide AI guidance templates for common debugging scenarios

### 3.3 Core Services Layer
- **Serial Manager**: Manages serial port connections and communication
- **Log Parser**: Parses incoming log data and detects error codes
- **Log Buffer**: Circular buffer for storing recent log entries
- **Error Registry**: Registry of known error codes with descriptions

### 3.4 Device Layer
- Embedded device (POS system) communicating via UART/Serial

---

## 4. Module Boundaries

### 4.1 Serial Manager
**Responsibility**: Serial port communication  
**Dependencies**: `pyserial-asyncio`  
**Interface**:
- `list_ports()` → List[PortInfo]
- `connect(port, baudrate)` → bool
- `disconnect()` → bool
- `send_command(command)` → bool
- `read_async()` → AsyncIterator[str]
- `get_status()` → ConnectionStatus

### 4.2 Log Parser
**Responsibility**: Parse and categorize log entries  
**Dependencies**: Error Registry  
**Interface**:
- `parse_line(raw_line)` → LogEntry
- `detect_errors(message)` → List[str]
- `infer_level(message, errors)` → LogLevel

### 4.3 Log Buffer
**Responsibility**: Store and retrieve recent logs  
**Dependencies**: None  
**Interface**:
- `add(log_entry)` → None
- `get_recent(count, filter)` → List[LogEntry]
- `search(query, regex)` → List[LogEntry]
- `clear()` → None

### 4.4 Error Registry
**Responsibility**: Error code definitions and lookup  
**Dependencies**: None  
**Interface**:
- `load_from_yaml(path)` → None
- `get_error(code)` → ErrorInfo
- `get_all()` → Dict[str, ErrorInfo]
- `get_by_type(error_type)` → List[ErrorInfo]

### 4.5 Tools Layer
**Responsibility**: Implement MCP tools  
**Dependencies**: Core Services  
**Modules**:
- `serial_tools.py`: Serial communication tools
- `log_tools.py`: Log retrieval and search tools
- `memory_tools.py`: Memory inspection tools

### 4.6 Resources Layer
**Responsibility**: Expose MCP resources  
**Dependencies**: Core Services  
**Modules**:
- `device_resources.py`: Device status and log resources

### 4.7 Prompts Layer
**Responsibility**: Provide AI guidance templates  
**Dependencies**: Error Registry  
**Modules**:
- `debug_prompts.py`: Debug session prompts

### 4.8 MCP Server
**Responsibility**: Main server coordination and FastMCP integration  
**Dependencies**: All layers  
**Interface**:
- Registers all tools, resources, and prompts
- Coordinates service lifecycle
- Handles MCP protocol communication

---

## 5. Data Flow

### 5.1 Log Processing Flow
```
Device → Serial Manager → Log Parser → Log Buffer
                              ↓
                       Error Registry
```

### 5.2 Tool Invocation Flow
```
AI Client → MCP Server → Tool Handler → Core Service → Device
                                           ↓
                                      Response Data
```

### 5.3 Resource Access Flow
```
AI Client → MCP Server → Resource Provider → Core Service → Data
```

---

## 6. Technology Stack

| Layer | Technology |
|-------|------------|
| Runtime | Python 3.11+ |
| MCP Framework | FastMCP (mcp[cli] ≥1.0.0) |
| Serial Comm | pyserial-asyncio ≥0.6 |
| Async | asyncio |
| Config | pydantic-settings ≥2.0 |
| Logging | structlog ≥24.0 |
| Error Codes | YAML |

---

## 7. Deployment Model

### 7.1 Single Process
- MCP server runs as single Python process
- Async I/O for serial communication
- No multi-process requirements

### 7.2 Configuration
- Serial port: Command-line argument
- Baud rate: Default 115200, configurable
- Error registry: YAML file in config/
- Log buffer size: Implementation-defined constant

---

## 8. Dependencies Graph

```mermaid
graph LR
    Server["server.py"]
    SM["serial_manager.py"]
    LP["log_parser.py"]
    LB["log_buffer.py"]
    ER["error_registry.py"]
    
    ST["serial_tools.py"]
    LT["log_tools.py"]
    MT["memory_tools.py"]
    DR["device_resources.py"]
    DP["debug_prompts.py"]
    
    Server --> ST
    Server --> LT
    Server --> MT
    Server --> DR
    Server --> DP
    
    ST --> SM
    LT --> LP
    LT --> LB
    MT --> SM
    DR --> SM
    DR --> LB
    DR --> ER
    DP --> ER
    
    LP --> ER
    
    style Server fill:#ff6b6b
    style SM fill:#4ecdc4
    style LP fill:#4ecdc4
    style LB fill:#4ecdc4
    style ER fill:#4ecdc4
```

---

## 9. Non-Functional Characteristics

### 9.1 Performance
- Minimize latency in serial communication
- Efficient log parsing
- Circular buffer to limit memory usage

### 9.2 Complexity
- Keep modules focused and single-responsibility
- Avoid premature optimization
- Clear separation of concerns

### 9.3 Maintainability
- Type hints throughout
- Structured logging
- Comprehensive error handling

---

## 10. Open Design Decisions

| ID | Decision | Status |
|----|----------|--------|
| DD-001 | Log buffer size (default: 10000) | To be finalized in implementation |
| DD-002 | Device command protocol format | Device-dependent, abstract interface |
| DD-003 | Memory read command format | Device-dependent, abstract interface |

---

**END OF DOCUMENT**
