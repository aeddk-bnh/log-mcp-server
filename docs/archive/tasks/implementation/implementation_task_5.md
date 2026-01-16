# IMPLEMENTATION TASK 5: Serial Tools Module

## ROLE
**IMPLEMENTATION AGENT** - Serial Tools (MCP Interface)

## AUTHORITY
- **Write Access**: `src/embedded_debug_mcp/tools/serial_tools.py`
- **Read Access**: Architecture docs, `serial_manager.py`

## CONTEXT
Implements MCP tools for serial communication using FastMCP framework.

### Dependencies
- Serial Manager module

## TASK OBJECTIVE
Implement 5 MCP tools:
1. `list_serial_ports` - List available COM ports
2. `connect_device` - Connect to device
3. `disconnect_device` - Disconnect from device
4. `send_command` - Send command to device
5. `get_device_status` - Get connection status

## REQUIRED OUTPUT

### Implementation
1. Import FastMCP and create `mcp = FastMCP()` instance
2. Create global `SerialManager` instance
3. Decorate each function with `@mcp.tool()`
4. Return dict with appropriate structure:
   - Success: `{"success": True, "data": ...}`
   - Error: `{"success": False, "error": "message"}`

## DEFINITION OF DONE
- [ ] All 5 tools implemented with `@mcp.tool()` decorator
- [ ] Tools return correct dict format
- [ ] Error handling with meaningful messages
- [ ] SerialManager methods called correctly

## EXAMPLE
```python
from mcp import FastMCP

mcp = FastMCP()
serial_manager = SerialManager()

@mcp.tool()
async def list_serial_ports() -> dict:
    ports = await serial_manager.list_ports()
    return {
        "success": True,
        "ports": [{"device": p.device, "description": p.description} for p in ports]
    }
```

---
**END OF TASK FILE**
