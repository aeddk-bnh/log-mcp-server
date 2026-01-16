# IMPLEMENTATION TASK 7: Memory Tools Module

## ROLE
**IMPLEMENTATION AGENT** - Memory Tools (MCP Interface)

## AUTHORITY
- **Write Access**: `src/embedded_debug_mcp/tools/memory_tools.py`
- **Read Access**: Architecture docs, `serial_manager.py`

## CONTEXT
Implements MCP tool for memory inspection via device commands.

### Dependencies
- Serial Manager module

## TASK OBJECTIVE
Implement:
1. `read_memory_hex` - Read memory and format as hex dump
2. Helper function to format hex dump

## REQUIRED OUTPUT

### Implementation
1. Send memory read command to device (format TBD, device-specific)
2. Parse device response (binary data)
3. Format as hex dump:
   ```
   00000000: 48 65 6c 6c 6f 20 57 6f  72 6c 64 21 00 00 00 00  |Hello World!....|
   00000010: ...
   ```

## DEFINITION OF DONE
- [ ] Tool implemented
- [ ] Hex dump formatting correct (16 bytes per row)
- [ ] ASCII representation included
- [ ] Handles device errors

## EXAMPLE
```python
def format_hex_dump(data: bytes, base_address: int) -> str:
    lines = []
    for i in range(0, len(data), 16):
        chunk = data[i:i+16]
        hex_part = " ".join(f"{b:02x}" for b in chunk)
        ascii_part = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        addr = base_address + i
        lines.append(f"{addr:08x}: {hex_part:<48} |{ascii_part}|")
    return "\n".join(lines)
```

---
**END OF TASK FILE**
