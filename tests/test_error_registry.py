"""
Unit Tests for Error Registry Module

Tests error code loading from YAML, lookup, and filtering functionality.
"""

import pytest
import yaml
from pathlib import Path
from embedded_debug_mcp.error_registry import ErrorRegistry, ErrorInfo


@pytest.fixture
def test_yaml(tmp_path):
    """
    Create a temporary YAML config file for testing.
    
    Returns:
        str: Path to temporary YAML file
    """
    yaml_content = """
errors:
  - code: E_TEST01
    description: Test error 1
    type: TEST
    severity: warning
  - code: E_TEST02
    description: Test error 2
    type: TEST
    severity: error
  - code: E_HW01
    description: Hardware error
    type: HW
    severity: critical
"""
    yaml_file = tmp_path / "test_errors.yaml"
    yaml_file.write_text(yaml_content)
    return str(yaml_file)


@pytest.fixture
def invalid_yaml(tmp_path):
    """
    Create an invalid YAML file for error testing.
    
    Returns:
        str: Path to invalid YAML file
    """
    yaml_file = tmp_path / "invalid.yaml"
    yaml_file.write_text("{{invalid yaml content::")
    return str(yaml_file)


@pytest.fixture
def missing_key_yaml(tmp_path):
    """
    Create a YAML file without 'errors' key.
    
    Returns:
        str: Path to YAML file missing required key
    """
    yaml_content = """
wrong_key:
  - code: E_TEST
"""
    yaml_file = tmp_path / "missing_key.yaml"
    yaml_file.write_text(yaml_content)
    return str(yaml_file)


class TestErrorRegistryLoading:
    """Test suite for YAML loading functionality"""
    
    def test_load_yaml_success(self, test_yaml):
        """
        GIVEN: Valid YAML config file exists
        WHEN: ErrorRegistry is initialized
        THEN: Errors are loaded successfully
        """
        registry = ErrorRegistry(test_yaml)
        
        # Verify all errors loaded
        all_errors = registry.get_all()
        assert len(all_errors) == 3
        assert "E_TEST01" in all_errors
        assert "E_TEST02" in all_errors
        assert "E_HW01" in all_errors
    
    def test_load_yaml_file_not_found(self):
        """
        GIVEN: Config file does not exist
        WHEN: ErrorRegistry is initialized
        THEN: FileNotFoundError is raised
        """
        with pytest.raises(FileNotFoundError) as exc_info:
            ErrorRegistry("/nonexistent/path/errors.yaml")
        
        assert "Error config file not found" in str(exc_info.value)
    
    def test_load_yaml_parse_error(self, invalid_yaml):
        """
        GIVEN: YAML file with invalid syntax
        WHEN: ErrorRegistry is initialized
        THEN: yaml.YAMLError is raised
        """
        with pytest.raises(yaml.YAMLError) as exc_info:
            ErrorRegistry(invalid_yaml)
        
        assert "Failed to parse YAML file" in str(exc_info.value)
    
    def test_load_yaml_missing_errors_key(self, missing_key_yaml):
        """
        GIVEN: YAML file without 'errors' key
        WHEN: ErrorRegistry is initialized
        THEN: ValueError is raised
        """
        with pytest.raises(ValueError) as exc_info:
            ErrorRegistry(missing_key_yaml)
        
        assert "missing 'errors' key" in str(exc_info.value)


class TestErrorLookup:
    """Test suite for error lookup functionality"""
    
    def test_get_error_valid_code(self, test_yaml):
        """
        GIVEN: ErrorRegistry is loaded with test data
        WHEN: get_error() is called with valid code
        THEN: Correct ErrorInfo is returned
        """
        registry = ErrorRegistry(test_yaml)
        error = registry.get_error("E_TEST01")
        
        assert error is not None
        assert isinstance(error, ErrorInfo)
        assert error.code == "E_TEST01"
        assert error.description == "Test error 1"
        assert error.error_type == "TEST"
        assert error.severity == "warning"
    
    def test_get_error_unknown_code(self, test_yaml):
        """
        GIVEN: ErrorRegistry is loaded
        WHEN: get_error() is called with unknown code
        THEN: None is returned
        """
        registry = ErrorRegistry(test_yaml)
        error = registry.get_error("E_UNKNOWN")
        
        assert error is None
    
    def test_get_error_empty_string(self, test_yaml):
        """
        GIVEN: ErrorRegistry is loaded
        WHEN: get_error() is called with empty string
        THEN: None is returned
        """
        registry = ErrorRegistry(test_yaml)
        error = registry.get_error("")
        
        assert error is None
    
    def test_get_error_case_sensitive(self, test_yaml):
        """
        GIVEN: ErrorRegistry is loaded
        WHEN: get_error() is called with wrong case
        THEN: None is returned (case-sensitive matching)
        """
        registry = ErrorRegistry(test_yaml)
        error = registry.get_error("e_test01")  # lowercase
        
        assert error is None


class TestGetAll:
    """Test suite for get_all() functionality"""
    
    def test_get_all(self, test_yaml):
        """
        GIVEN: ErrorRegistry is loaded with multiple errors
        WHEN: get_all() is called
        THEN: All error codes are returned as dictionary
        """
        registry = ErrorRegistry(test_yaml)
        all_errors = registry.get_all()
        
        assert isinstance(all_errors, dict)
        assert len(all_errors) == 3
        assert all(isinstance(v, ErrorInfo) for v in all_errors.values())
    
    def test_get_all_returns_copy(self, test_yaml):
        """
        GIVEN: ErrorRegistry is loaded
        WHEN: get_all() is called and result is modified
        THEN: Internal state is not affected (returns copy)
        """
        registry = ErrorRegistry(test_yaml)
        all_errors_1 = registry.get_all()
        
        # Modify returned dict
        all_errors_1["E_FAKE"] = ErrorInfo("E_FAKE", "Fake", "TEST", "info")
        
        # Get again and verify original is unchanged
        all_errors_2 = registry.get_all()
        assert "E_FAKE" not in all_errors_2
        assert len(all_errors_2) == 3


class TestGetByType:
    """Test suite for get_by_type() filtering"""
    
    def test_get_by_type_matches(self, test_yaml):
        """
        GIVEN: ErrorRegistry with multiple error types
        WHEN: get_by_type() is called with existing type
        THEN: Only errors of that type are returned
        """
        registry = ErrorRegistry(test_yaml)
        test_errors = registry.get_by_type("TEST")
        
        assert len(test_errors) == 2
        assert all(e.error_type == "TEST" for e in test_errors)
        
        # Verify specific codes
        codes = [e.code for e in test_errors]
        assert "E_TEST01" in codes
        assert "E_TEST02" in codes
    
    def test_get_by_type_single_match(self, test_yaml):
        """
        GIVEN: ErrorRegistry loaded
        WHEN: get_by_type() is called for type with single error
        THEN: List with one error is returned
        """
        registry = ErrorRegistry(test_yaml)
        hw_errors = registry.get_by_type("HW")
        
        assert len(hw_errors) == 1
        assert hw_errors[0].code == "E_HW01"
        assert hw_errors[0].error_type == "HW"
    
    def test_get_by_type_no_matches(self, test_yaml):
        """
        GIVEN: ErrorRegistry loaded
        WHEN: get_by_type() is called with non-existent type
        THEN: Empty list is returned
        """
        registry = ErrorRegistry(test_yaml)
        network_errors = registry.get_by_type("NETWORK")
        
        assert isinstance(network_errors, list)
        assert len(network_errors) == 0
    
    def test_get_by_type_case_sensitive(self, test_yaml):
        """
        GIVEN: ErrorRegistry loaded
        WHEN: get_by_type() is called with wrong case
        THEN: Empty list is returned (case-sensitive matching)
        """
        registry = ErrorRegistry(test_yaml)
        errors = registry.get_by_type("test")  # lowercase
        
        assert len(errors) == 0


class TestIntegrationWithRealConfig:
    """Integration tests using actual error_codes.yaml"""
    
    def test_load_real_config(self):
        """
        GIVEN: Real error_codes.yaml exists in config/
        WHEN: ErrorRegistry is initialized with real config
        THEN: All expected errors are loaded
        """
        config_path = Path(__file__).parent.parent / "config" / "error_codes.yaml"
        
        if not config_path.exists():
            pytest.skip("Real config file not found")
        
        registry = ErrorRegistry(str(config_path))
        
        # Verify some known errors from SPEC
        assert registry.get_error("E_B01") is not None
        assert registry.get_error("E_B05") is not None
        assert registry.get_error("E_10040002") is not None
        assert registry.get_error("E_OUT_OF_MEMORY") is not None
    
    def test_real_config_error_types(self):
        """
        GIVEN: Real error_codes.yaml is loaded
        WHEN: Errors are queried by type
        THEN: Correct categorization is verified
        """
        config_path = Path(__file__).parent.parent / "config" / "error_codes.yaml"
        
        if not config_path.exists():
            pytest.skip("Real config file not found")
        
        registry = ErrorRegistry(str(config_path))
        
        # Test HW type errors
        hw_errors = registry.get_by_type("HW")
        assert len(hw_errors) > 0
        hw_codes = [e.code for e in hw_errors]
        assert "E_B01" in hw_codes
        
        # Test NETWORK type errors
        network_errors = registry.get_by_type("NETWORK")
        assert len(network_errors) > 0
        network_codes = [e.code for e in network_errors]
        assert "E_10040002" in network_codes
