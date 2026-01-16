# TESTING TASK 2: Log Buffer Tests

## ROLE
**TEST ENGINEER** - Log Buffer Module Testing

## AUTHORITY
- **Write Access**: `tests/test_log_buffer.py`
- **Read Access**: `src/embedded_debug_mcp/log_buffer.py`

## TASK OBJECTIVE
Write unit tests for Log Buffer's circular buffer, filtering, and search functionality.

## TEST STRATEGY

### Test Cases
1. **test_add_entry** - Add entries successfully
2. **test_circular_overflow** - Evict old entries when full
3. **test_get_recent** - Return recent N entries
4. **test_get_recent_with_filter** - Apply filter function
5. **test_search_text** - Text search (case-insensitive)
6. **test_search_regex** - Regex search
7. **test_clear** - Clear all entries
8. **test_len** - Return correct count

## REQUIRED OUTPUT

```python
import pytest
from embedded_debug_mcp.log_buffer import LogBuffer, LogEntry

@pytest.fixture
def sample_entry():
    return LogEntry(
        timestamp="2026-01-15T10:00:00Z",
        tag="TEST",
        level="info",
        message="Test message",
        raw="TEST: Test message",
        errors=[]
    )

def test_circular_overflow():
    buffer = LogBuffer(max_size=3)
    for i in range(5):
        entry = LogEntry(...)
        buffer.add(entry)
    assert len(buffer) == 3  # Only last 3 entries
```

## DEFINITION OF DONE
- [ ] All test cases implemented
- [ ] Tests pass
- [ ] Coverage ≥ 95%

---
**END OF TASK FILE**
