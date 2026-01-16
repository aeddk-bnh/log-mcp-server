# IMPLEMENTATION TASK 3: Serial Manager Module

## ROLE
**IMPLEMENTATION AGENT** - Serial Manager Module

## AUTHORITY
- **Write Access**: `src/embedded_debug_mcp/serial_manager.py`
- **Read Access**: Architecture docs
- **No Access**: All other source files

## RULES
1. Single Responsibility: Implement ONLY Serial Manager
2. Use `pyserial-asyncio` for async serial communication
3. Handle connection errors gracefully
4. Use Python 3.11+ async/await

## CONTEXT
Manages serial port connections and async communication with embedded devices via UART.

### Dependencies
- **Dependencies**: `pyserial-asyncio`
- **Depended By**: Serial Tools, Memory Tools, Device Resources

## TASK OBJECTIVE
Implement `SerialManager` class with:
1. List available serial ports
2. Connect/disconnect to serial port
3. Send commands
4. Read lines asynchronously
5. Track connection status

## REQUIRED OUTPUT

### Implementation Requirements
1. **List Ports**: Use `serial.tools.list_ports.comports()`
2. **Connect**: Open serial connection with `serial_asyncio.open_serial_connection()`
3. **Disconnect**: Close reader/writer properly
4. **Send Command**: Write to serial with newline
5. **Read Line**: Read asynchronously, decode UTF-8
6. **Status**: Track connection state

## DEFINITION OF DONE
- [ ] Lists serial ports correctly
- [ ] Connects to serial port successfully
- [ ] Disconnects properly
- [ ] Sends commands over serial
- [ ] Reads lines asynchronously
- [ ] Handles connection errors
- [ ] Returns correct status

## EXAMPLE USAGE
```python
manager = SerialManager()
ports = await manager.list_ports()
await manager.connect("COM3", 115200)
await manager.send_command("read_memory 0x1000 256")
line = await manager.read_line()
await manager.disconnect()
```

---
**END OF TASK FILE**
