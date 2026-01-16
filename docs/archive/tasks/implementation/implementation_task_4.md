# IMPLEMENTATION TASK 4: Log Parser Module

## ROLE
**IMPLEMENTATION AGENT** - Log Parser Module

## AUTHORITY
- **Write Access**: `src/embedded_debug_mcp/log_parser.py`
- **Read Access**: Architecture docs, `error_registry.py`, `log_buffer.py`
- **No Access**: Other source files

## RULES
1. Single Responsibility: Implement ONLY Log Parser
2. Use regex for error code detection
3. Follow level inference rules from SPEC

## CONTEXT
Parses log lines in format `TAG: message` and detects error codes matching pattern `E_[A-Z0-9_]+`.

### Dependencies
- **Dependencies**: Error Registry
- **Depended By**: Log Tools

## TASK OBJECTIVE
Implement `LogParser` class with:
1. Parse `TAG: message` format
2. Detect error codes using regex
3. Infer log level from content
4. Create `LogEntry` with timestamp

## REQUIRED OUTPUT

### Implementation Requirements
1. **Parse Line**: Split on first `:`, extract tag and message
2. **Detect Errors**: Regex pattern `E_[A-Z0-9_]+`
3. **Infer Level**:
   - Has error codes → "error"
   - Contains "error" (case-insensitive) → "error"
   - Contains "warn" → "warning"
   - Default → "debug"
4. **Timestamp**: Use ISO8601 format from `datetime.now(timezone.utc)`

## DEFINITION OF DONE
- [ ] Parses `TAG: message` correctly
- [ ] Detects all error code patterns
- [ ] Infers log levels correctly
- [ ] Handles malformed lines gracefully
- [ ] Creates LogEntry with proper timestamp

## EXAMPLE USAGE
```python
parser = LogParser(error_registry)
entry = parser.parse_line("PRINTER: E_B01 detected")
# entry.tag == "PRINTER"
# entry.level == "error"
# entry.errors == ["E_B01"]
```

---
**END OF TASK FILE**
