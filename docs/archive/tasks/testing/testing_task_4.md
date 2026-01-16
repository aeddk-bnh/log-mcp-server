# TESTING TASK 4: Log Parser Tests

## ROLE
**TEST ENGINEER** - Log Parser Module Testing

## AUTHORITY
- **Write Access**: `tests/test_log_parser.py`
- **Read Access**: `src/embedded_debug_mcp/log_parser.py`

## TASK OBJECTIVE
Test log parsing, error detection, and level inference.

## TEST STRATEGY

### Test Cases
1. **test_parse_valid_line** - Parse TAG: message
2. **test_detect_single_error** - Detect one error code
3. **test_detect_multiple_errors** - Detect multiple codes
4. **test_infer_level_with_error_code** - Level = "error"
5. **test_infer_level_with_error_keyword** - Level = "error"
6. **test_infer_level_with_warn** - Level = "warning"
7. **test_infer_level_default** - Level = "debug"
8. **test_malformed_line** - Handle gracefully

## REQUIRED OUTPUT

```python
from embedded_debug_mcp.log_parser import LogParser
from embedded_debug_mcp.error_registry import ErrorRegistry

@pytest.fixture
def parser(tmp_path):
    # Create minimal YAML for testing
    yaml_file = tmp_path / "errors.yaml"
    yaml_file.write_text("errors: []")
    registry = ErrorRegistry(str(yaml_file))
    return LogParser(registry)

def test_detect_multiple_errors(parser):
    errors = parser.detect_errors("E_B01 and E_B02 detected")
    assert errors == ["E_B01", "E_B02"]
```

## DEFINITION OF DONE
- [ ] All test cases implemented
- [ ] Tests pass
- [ ] Coverage ≥ 95%

---
**END OF TASK FILE**
