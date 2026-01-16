"""
Unit Tests for Log Parser Module

Tests log parsing logic, error detection regex, and log level inference rules.
"""

import pytest
from unittest.mock import MagicMock
from embedded_debug_mcp.log_parser import LogParser
from embedded_debug_mcp.log_buffer import LogEntry

@pytest.fixture
def mock_registry():
    """Create a mock ErrorRegistry."""
    return MagicMock()

@pytest.fixture
def parser(mock_registry):
    """Create LogParser with mock registry."""
    return LogParser(mock_registry)

class TestLogParsing:
    """Test parse_line functionality"""

    def test_parse_valid_line(self, parser):
        """
        GIVEN: A standard log line "TAG: Message"
        WHEN: parse_line() is called
        THEN: Returns LogEntry with correct tag and message
        """
        line = "SYSTEM: Boot complete"
        entry = parser.parse_line(line)
        
        assert isinstance(entry, LogEntry)
        assert entry.tag == "SYSTEM"
        assert entry.message == "Boot complete"
        assert entry.raw == line
        assert entry.timestamp is not None

    def test_parse_malformed_line(self, parser):
        """
        GIVEN: A line without a colon separator
        WHEN: parse_line() is called
        THEN: Returns LogEntry with UNKNOWN tag
        """
        line = "Just a raw message"
        entry = parser.parse_line(line)
        
        assert entry.tag == "UNKNOWN"
        assert entry.message == "Just a raw message"
        assert entry.raw == line

    def test_parse_empty_line(self, parser):
        """
        GIVEN: Empty string
        WHEN: parse_line() is called
        THEN: Returns entry with empty message
        """
        line = ""
        entry = parser.parse_line(line)
        
        assert entry.tag == "UNKNOWN"
        assert entry.message == ""

class TestErrorDetection:
    """Test detect_errors functionality"""

    def test_detect_single_error(self, parser):
        """
        GIVEN: Message containing one error code
        WHEN: detect_errors() is called
        THEN: Returns list with one code
        """
        msg = "Critical failure E_B05 detected"
        errors = parser.detect_errors(msg)
        assert errors == ["E_B05"]

    def test_detect_multiple_errors(self, parser):
        """
        GIVEN: Message containing multiple error codes
        WHEN: detect_errors() is called
        THEN: Returns all codes
        """
        msg = "Cascade failure: E_B05 caused E_NET01"
        errors = parser.detect_errors(msg)
        assert "E_B05" in errors
        assert "E_NET01" in errors
        assert len(errors) == 2

    def test_detect_no_errors(self, parser):
        """
        GIVEN: Message with no error codes
        WHEN: detect_errors() is called
        THEN: Returns empty list
        """
        msg = "Standard operation normal"
        errors = parser.detect_errors(msg)
        assert errors == []

    def test_detect_error_boundary(self, parser):
        """
        GIVEN: Error codes with underscores and numbers
        WHEN: detect_errors() is called
        THEN: Parses correctly
        """
        msg = "Code E_123_ABC is valid"
        errors = parser.detect_errors(msg)
        assert errors == ["E_123_ABC"]

class TestLevelInference:
    """Test infer_level functionality"""

    def test_infer_level_with_error_code(self, parser):
        """
        GIVEN: Message has error code
        WHEN: infer_level() is called
        THEN: Returns 'error'
        """
        # Even if text doesn't say "error", the code implies it
        level = parser.infer_level("Status check E_FAIL", ["E_FAIL"])
        assert level == "error"

    def test_infer_level_with_error_keyword(self, parser):
        """
        GIVEN: Message contains 'error' text but no code
        WHEN: infer_level() is called
        THEN: Returns 'error'
        """
        level = parser.infer_level("System error occurred", [])
        assert level == "error"

    def test_infer_level_case_insensitive(self, parser):
        """
        GIVEN: Message contains 'ERROR' or 'Error'
        WHEN: infer_level() is called
        THEN: Returns 'error'
        """
        level = parser.infer_level("Critical ERROR found", [])
        assert level == "error"

    def test_infer_level_with_warn(self, parser):
        """
        GIVEN: Message contains 'warn'
        WHEN: infer_level() is called
        THEN: Returns 'warning'
        """
        level = parser.infer_level("Memory warning trigger", [])
        assert level == "warning"

    def test_infer_level_default(self, parser):
        """
        GIVEN: Regular message
        WHEN: infer_level() is called
        THEN: Returns 'debug'
        """
        level = parser.infer_level("Just info", [])
        assert level == "debug"

    def test_infer_level_priority(self, parser):
        """
        GIVEN: Message has both 'warn' and 'error'
        WHEN: infer_level() is called
        THEN: 'error' takes precedence
        """
        level = parser.infer_level("Warning: critical error", [])
        assert level == "error"
