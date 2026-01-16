# IMPLEMENTATION TASK 10: MCP Server Integration

## ROLE
**IMPLEMENTATION AGENT** - MCP Server (Main Integration)

## AUTHORITY
- **Write Access**: `src/embedded_debug_mcp/server.py`, `__init__.py`, `pyproject.toml`, `README.md`
- **Read Access**: All modules

## CONTEXT
Main MCP server that coordinates all components, registers tools/resources/prompts, and runs the server.

### Dependencies
- All modules (1-9)

## TASK OBJECTIVE
1. Initialize FastMCP server
2. Initialize all service instances
3. Register all tools, resources, prompts
4. Implement background log reader task
5. Implement main entry point
6. Create `pyproject.toml` with dependencies
7. Create `README.md` with usage instructions

## REQUIRED OUTPUT

### Implementation

**server.py**:
```python
from mcp import FastMCP
import asyncio

mcp = FastMCP("embedded-debug-mcp")

# Initialize services
error_registry = ErrorRegistry("config/error_codes.yaml")
log_buffer = LogBuffer()
serial_manager = SerialManager()
log_parser = LogParser(error_registry)

# Import and register modules
from .tools import serial_tools, log_tools, memory_tools
from .resources import device_resources
from .prompts import debug_prompts

async def log_reader_task():
    while True:
        if serial_manager.get_status().connected:
            line = await serial_manager.read_line()
            if line:
                entry = log_parser.parse_line(line)
                log_buffer.add(entry)
        await asyncio.sleep(0.01)

async def main():
    reader_task = asyncio.create_task(log_reader_task())
    try:
        await mcp.run()
    finally:
        reader_task.cancel()
```

**pyproject.toml**:
```toml
[project]
name = "embedded-debug-mcp"
version = "0.1.0"
dependencies = [
    "mcp[cli]>=1.0.0",
    "pyserial-asyncio>=0.6",
    "pydantic-settings>=2.0",
    "structlog>=24.0",
    "pyyaml>=6.0",
]
```

## DEFINITION OF DONE
- [ ] Server initializes all components
- [ ] All tools/resources/prompts registered
- [ ] Background log reader works
- [ ] Graceful shutdown
- [ ] `pyproject.toml` created
- [ ] `README.md` with usage instructions

---
**END OF TASK FILE**
