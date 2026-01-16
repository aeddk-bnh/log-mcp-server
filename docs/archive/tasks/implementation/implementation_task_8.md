# IMPLEMENTATION TASK 8: Device Resources Module

## ROLE
**IMPLEMENTATION AGENT** - Device Resources (MCP Interface)

## AUTHORITY
- **Write Access**: `src/embedded_debug_mcp/resources/device_resources.py`
- **Read Access**: Architecture docs, all core modules

## CONTEXT
Implements MCP resources for exposing device state as read-only data.

### Dependencies
- Serial Manager, Log Buffer, Error Registry

## TASK OBJECTIVE
Implement 4 MCP resources:
1. `device://status` - Device connection status
2. `device://logs/recent` - Recent 100 logs
3. `device://logs/errors` - Error logs only
4. `device://errors/registry` - All error codes

## REQUIRED OUTPUT

### Implementation
1. Create global service instances
2. Decorate functions with `@mcp.resource(uri)`
3. Return JSON string

## DEFINITION OF DONE
- [ ] All 4 resources implemented
- [ ] Resources return valid JSON
- [ ] Error logs filtered correctly

## EXAMPLE
```python
import json

@mcp.resource("device://status")
async def get_device_status_resource() -> str:
    status = serial_manager.get_status()
    return json.dumps(asdict(status))
```

---
**END OF TASK FILE**
