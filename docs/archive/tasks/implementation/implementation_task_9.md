# IMPLEMENTATION TASK 9: Debug Prompts Module

## ROLE
**IMPLEMENTATION AGENT** - Debug Prompts (MCP Interface)

## AUTHORITY
- **Write Access**: `src/embedded_debug_mcp/prompts/debug_prompts.py`
- **Read Access**: Architecture docs, `error_registry.py`

## CONTEXT
Implements MCP prompts to provide AI guidance templates for debugging.

### Dependencies
- Error Registry

## TASK OBJECTIVE
Implement 4 MCP prompts:
1. `analyze_crash` - Crash analysis guidance
2. `explain_error` - Error code explanation
3. `suggest_fix` - Fix suggestion
4. `debug_session` - Guided debug session

## REQUIRED OUTPUT

### Implementation
1. Decorate functions with `@mcp.prompt()`
2. Return formatted string with guidance for AI
3. Look up error codes from ErrorRegistry
4. Include troubleshooting steps

## DEFINITION OF DONE
- [ ] All 4 prompts implemented
- [ ] Prompts provide clear AI guidance
- [ ] Error code lookup integrated

## EXAMPLE
```python
@mcp.prompt()
async def explain_error(error_code: str) -> str:
    error = error_registry.get_error(error_code)
    if not error:
        return f"Unknown error code: {error_code}"
    
    return f"""
# Error Code Explanation: {error.code}

**Description**: {error.description}
**Type**: {error.error_type}
**Severity**: {error.severity}

## Troubleshooting Steps
1. Check device status
2. Review recent logs
3. ...
"""
```

---
**END OF TASK FILE**
