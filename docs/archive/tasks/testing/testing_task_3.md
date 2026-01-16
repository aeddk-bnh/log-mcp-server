# TESTING TASK 3: Serial Manager Tests

## ROLE
**TEST ENGINEER** - Serial Manager Module Testing

## AUTHORITY
- **Write Access**: `tests/test_serial_manager.py`
- **Read Access**: `src/embedded_debug_mcp/serial_manager.py`

## TASK OBJECTIVE
Write unit tests with mocked serial port for connection, communication, and status tracking.

## TEST STRATEGY

### Test Cases
1. **test_list_ports** - List serial ports
2. **test_connect_success** - Connect successfully
3. **test_connect_failure** - Handle connection error
4. **test_disconnect** - Disconnect properly
5. **test_send_command** - Send command over serial
6. **test_read_line** - Read line asynchronously
7. **test_get_status** - Return correct status

## REQUIRED OUTPUT

```python
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from embedded_debug_mcp.serial_manager import SerialManager

@pytest.mark.asyncio
async def test_connect_success():
    manager = SerialManager()
    with patch('serial_asyncio.open_serial_connection') as mock_open:
        mock_open.return_value = (AsyncMock(), AsyncMock())
        result = await manager.connect("COM3", 115200)
        assert result is True
        assert manager.get_status().connected is True
```

## DEFINITION OF DONE
- [ ] All test cases implemented
- [ ] Serial port mocked with AsyncMock
- [ ] Tests pass
- [ ] Coverage ≥ 90%

---
**END OF TASK FILE**
