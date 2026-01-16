# TESTING TASK 1: Error Registry Tests

## ROLE
**TEST ENGINEER** - Error Registry Module Testing

## AUTHORITY
- **Write Access**: `tests/test_error_registry.py`
- **Read Access**: `src/embedded_debug_mcp/error_registry.py`, `config/error_codes.yaml`

## RULES
1. Single Responsibility: Test ONLY Error Registry
2. Unit tests only (no integration)
3. Use `pytest` framework
4. Mock file I/O if needed
5. Aim for 100% coverage

## CONTEXT
Test the Error Registry module to ensure correct YAML loading, error lookup, and filtering functionality.

## TASK OBJECTIVE
Write unit tests for:
1. YAML loading (success and error cases)
2. Error lookup by code
3. Get all errors
4. Filter by type

## TEST STRATEGY

### Test Cases

1. **test_load_yaml_success** - Load valid YAML file
2. **test_load_yaml_file_not_found** - Handle missing file
3. **test_load_yaml_parse_error** - Handle invalid YAML
4. **test_get_error_valid_code** - Return correct ErrorInfo
5. **test_get_error_unknown_code** - Return None
6. **test_get_all** - Return all errors
7. **test_get_by_type_matches** - Filter by type correctly
8. **test_get_by_type_no_matches** - Return empty list

## REQUIRED OUTPUT

### Test Implementation

```python
import pytest
from pathlib import Path
from embedded_debug_mcp.error_registry import ErrorRegistry, ErrorInfo

@pytest.fixture
def test_yaml(tmp_path):
    yaml_content = """
errors:
  - code: E_TEST01
    description: Test error
    type: TEST
    severity: warning
"""
    yaml_file = tmp_path / "test_errors.yaml"
    yaml_file.write_text(yaml_content)
    return str(yaml_file)

def test_load_yaml_success(test_yaml):
    registry = ErrorRegistry(test_yaml)
    error = registry.get_error("E_TEST01")
    assert error is not None
    assert error.code == "E_TEST01"
    assert error.description == "Test error"

def test_get_error_unknown_code(test_yaml):
    registry = ErrorRegistry(test_yaml)
    error = registry.get_error("E_UNKNOWN")
    assert error is None

# ... more tests
```

## DEFINITION OF DONE
- [ ] All 8+ test cases implemented
- [ ] Tests use pytest fixtures
- [ ] File I/O mocked with tmp_path
- [ ] All tests pass
- [ ] Code coverage ≥ 95%

---
**END OF TASK FILE**
