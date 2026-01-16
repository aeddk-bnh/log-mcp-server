# IMPLEMENTATION TASK 1: Error Registry Module

## ROLE

You are an **IMPLEMENTATION AGENT** responsible for implementing the Error Registry module.

## AUTHORITY

- **Write Access**: `src/embedded_debug_mcp/error_registry.py`, `config/error_codes.yaml`
- **Read Access**: `docs/SPEC.md`, `docs/architecture/system_structure.md`, `docs/architecture/module_breakdown.md`
- **No Access**: All other source files

## RULES

1. **Single Responsibility**: Implement ONLY the Error Registry module
2. **No Refactoring**: Do not modify existing implementations
3. **Minimal Implementation**: Implement only what is specified
4. **Type Hints**: Use Python 3.11+ type hints throughout
5. **Error Handling**: Handle errors gracefully with meaningful messages
6. **No Premature Optimization**: Focus on correctness first

## CONTEXT

### System Overview

The Error Registry module loads and manages error code definitions from a YAML configuration file. It provides lookup capabilities for error information by code or type.

### Dependencies

- **Dependencies**: None (foundation module)
- **Depended By**: Log Parser, Debug Prompts, Device Resources

### Data Structures

```python
@dataclass
class ErrorInfo:
    code: str           # e.g., "E_B01"
    description: str    # e.g., "Printer paper empty"
    error_type: str     # e.g., "HW", "NETWORK", "USB"
    severity: str       # "info" | "warning" | "error" | "critical"
```

## TASK OBJECTIVE

Implement the `ErrorRegistry` class in `src/embedded_debug_mcp/error_registry.py` with the following functionality:

1. **Load error codes from YAML** configuration file
2. **Get error by code**: Return `ErrorInfo` or `None`
3. **Get all errors**: Return dictionary of all error codes
4. **Filter by type**: Return list of errors matching a type

## FILE PERMISSIONS

### Allowed to Create/Modify
- `src/embedded_debug_mcp/error_registry.py` (skeleton exists)
- `config/error_codes.yaml` (already created)

### Read-Only
- `docs/SPEC.md`
- `docs/architecture/module_breakdown.md`

## TODO MAP

The following TODOs exist in `error_registry.py`:

1. `TODO(implementation_task_1.md): Implement __init__ to load error codes from YAML`
2. `TODO(implementation_task_1.md): Load and parse YAML file`
3. `TODO(implementation_task_1.md): Populate internal error code dictionary`
4. `TODO(implementation_task_1.md): Implement get_error method`
5. `TODO(implementation_task_1.md): Implement error code lookup`
6. `TODO(implementation_task_1.md): Implement get_all method`
7. `TODO(implementation_task_1.md): Return all error codes`
8. `TODO(implementation_task_1.md): Implement get_by_type method`
9. `TODO(implementation_task_1.md): Filter errors by type`

## REQUIRED OUTPUT

### Implementation Requirements

1. **YAML Loading**
   - Use `pyyaml` library to load configuration
   - Handle file not found errors
   - Handle YAML parsing errors

2. **Data Storage**
   - Store errors in internal dictionary: `dict[str, ErrorInfo]`
   - Key: error code (e.g., "E_B01")
   - Value: ErrorInfo dataclass

3. **Error Lookup**
   - `get_error(code)` returns `ErrorInfo | None`
   - Case-sensitive code matching
   - Return `None` for unknown codes

4. **Get All Errors**
   - Return complete dictionary of all errors
   - Return copy to prevent external modification

5. **Filter by Type**
   - Return list of `ErrorInfo` matching the specified type
   - Case-sensitive type matching
   - Return empty list if no matches

### YAML Format (Already Created)

```yaml
errors:
  - code: E_B01
    description: Printer paper empty
    type: HW
    severity: warning
```

## DEFINITION OF DONE

- [ ] `ErrorRegistry.__init__` loads YAML file successfully
- [ ] YAML parsing errors are handled with meaningful exceptions
- [ ] File not found errors are handled with meaningful exceptions
- [ ] `get_error()` returns correct `ErrorInfo` for valid codes
- [ ] `get_error()` returns `None` for unknown codes
- [ ] `get_all()` returns dictionary of all errors
- [ ] `get_by_type()` filters errors correctly
- [ ] All type hints are present
- [ ] Code follows Python best practices
- [ ] No external dependencies beyond `pyyaml`

## EXAMPLE USAGE

```python
# Initialize registry
registry = ErrorRegistry("config/error_codes.yaml")

# Get specific error
error = registry.get_error("E_B01")
if error:
    print(f"{error.code}: {error.description} [{error.severity}]")

# Get all errors
all_errors = registry.get_all()
print(f"Total errors: {len(all_errors)}")

# Filter by type
hw_errors = registry.get_by_type("HW")
print(f"Hardware errors: {len(hw_errors)}")
```

## ERROR HANDLING

```python
# File not found
try:
    registry = ErrorRegistry("nonexistent.yaml")
except FileNotFoundError as e:
    print(f"Config file not found: {e}")

# YAML parsing error
try:
    registry = ErrorRegistry("invalid.yaml")
except yaml.YAMLError as e:
    print(f"YAML parsing error: {e}")
```

---

**END OF TASK FILE**
