# IMPLEMENTATION TASK 6: Log Tools Module

## ROLE
**IMPLEMENTATION AGENT** - Log Tools (MCP Interface)

## AUTHORITY
- **Write Access**: `src/embedded_debug_mcp/tools/log_tools.py`
- **Read Access**: Architecture docs, `log_parser.py`, `log_buffer.py`

## CONTEXT
Implements MCP tools for log retrieval and search.

### Dependencies
- Log Parser, Log Buffer modules

## TASK OBJECTIVE
Implement 4 MCP tools:
1. `get_recent_logs` - Get recent log entries with filtering
2. `search_logs` - Search logs by text or regex
3. `get_errors` - Get error logs only
4. `clear_log_buffer` - Clear log buffer

## REQUIRED OUTPUT

### Implementation
1. Create global `LogBuffer` and `LogParser` instances
2. Decorate functions with `@mcp.tool()`
3. Parse filter parameter (e.g., "level:error", "tag:PAYMENT")
4. Convert `LogEntry` to dict for JSON serialization

## DEFINITION OF DONE
- [ ] All 4 tools implemented
- [ ] Filter parsing works (level, tag, text)
- [ ] Search functionality works
- [ ] Error-only filtering works
- [ ] Returns proper dict format

## EXAMPLE
```python
@mcp.tool()
async def get_recent_logs(count: int = 100, filter: str | None = None) -> dict:
    filter_fn = None
    if filter:
        # Parse filter: "level:error", "tag:PAYMENT", etc.
        if filter.startswith("level:"):
            level = filter.split(":")[1]
            filter_fn = lambda e: e.level == level
    
    logs = log_buffer.get_recent(count, filter_fn)
    return {"success": True, "logs": [asdict(log) for log in logs]}
```

---
**END OF TASK FILE**
