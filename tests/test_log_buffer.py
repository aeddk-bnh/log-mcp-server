"""
Unit Tests for Log Buffer Module

Tests circular buffer functionality, filtering, and search capabilities.
"""

import pytest
import re
from embedded_debug_mcp.log_buffer import LogBuffer, LogEntry


@pytest.fixture
def sample_entry():
    """
    Create a sample log entry for testing.
    
    Returns:
        LogEntry: Test log entry
    """
    return LogEntry(
        timestamp="2026-01-15T10:00:00Z",
        tag="TEST",
        level="info",
        message="Test message",
        raw="TEST: Test message",
        errors=[]
    )


@pytest.fixture
def error_entry():
    """
    Create a log entry with error code.
    
    Returns:
        LogEntry: Error log entry
    """
    return LogEntry(
        timestamp="2026-01-15T10:01:00Z",
        tag="ERROR",
        level="error",
        message="Device failure E_B05",
        raw="ERROR: Device failure E_B05",
        errors=["E_B05"]
    )


@pytest.fixture
def populated_buffer():
    """
    Create a buffer with sample entries.
    
    Returns:
        LogBuffer: Buffer with 5 entries
    """
    buffer = LogBuffer(max_size=100)
    
    entries = [
        LogEntry("2026-01-15T10:00:00Z", "INIT", "info", "System starting", "INIT: System starting", []),
        LogEntry("2026-01-15T10:01:00Z", "ERROR", "error", "Failed E_B01", "ERROR: Failed E_B01", ["E_B01"]),
        LogEntry("2026-01-15T10:02:00Z", "DEBUG", "debug", "Memory allocated", "DEBUG: Memory allocated", []),
        LogEntry("2026-01-15T10:03:00Z", "WARN", "warning", "Timeout warning", "WARN: Timeout warning", []),
        LogEntry("2026-01-15T10:04:00Z", "INFO", "info", "Operation complete", "INFO: Operation complete", []),
    ]
    
    for entry in entries:
        buffer.add(entry)
    
    return buffer


class TestLogBufferBasics:
    """Test suite for basic buffer operations"""
    
    def test_add_entry(self, sample_entry):
        """
        GIVEN: Empty log buffer
        WHEN: Entry is added
        THEN: Entry is stored successfully
        """
        buffer = LogBuffer()
        buffer.add(sample_entry)
        
        assert len(buffer) == 1
        recent = buffer.get_recent(count=1)
        assert len(recent) == 1
        assert recent[0].message == "Test message"
    
    def test_len_returns_correct_count(self, populated_buffer):
        """
        GIVEN: Buffer with 5 entries
        WHEN: len() is called
        THEN: Returns 5
        """
        assert len(populated_buffer) == 5
    
    def test_empty_buffer_length(self):
        """
        GIVEN: Newly created empty buffer
        WHEN: len() is called
        THEN: Returns 0
        """
        buffer = LogBuffer()
        assert len(buffer) == 0


class TestCircularBufferBehavior:
    """Test suite for circular buffer overflow behavior"""
    
    def test_circular_overflow(self):
        """
        GIVEN: Buffer with max_size=3
        WHEN: 5 entries are added
        THEN: Only last 3 entries are kept
        """
        buffer = LogBuffer(max_size=3)
        
        for i in range(5):
            entry = LogEntry(
                timestamp=f"2026-01-15T10:00:0{i}Z",
                tag="TEST",
                level="info",
                message=f"Message {i}",
                raw=f"TEST: Message {i}",
                errors=[]
            )
            buffer.add(entry)
        
        assert len(buffer) == 3  # Only last 3 entries
        
        # Verify we have entries 2, 3, 4 (newest first)
        recent = buffer.get_recent(count=3)
        assert recent[0].message == "Message 4"
        assert recent[1].message == "Message 3"
        assert recent[2].message == "Message 2"
    
    def test_circular_overflow_at_boundary(self):
        """
        GIVEN: Buffer with max_size=3 and 3 entries
        WHEN: 1 more entry is added
        THEN: Oldest entry is evicted
        """
        buffer = LogBuffer(max_size=3)
        
        # Add exactly max_size entries
        for i in range(3):
            buffer.add(LogEntry(
                timestamp=f"2026-01-15T10:00:0{i}Z",
                tag="TEST",
                level="info",
                message=f"Message {i}",
                raw=f"TEST: Message {i}",
                errors=[]
            ))
        
        assert len(buffer) == 3
        
        # Add one more
        buffer.add(LogEntry(
            timestamp="2026-01-15T10:00:03Z",
            tag="TEST",
            level="info",
            message="Message 3",
            raw="TEST: Message 3",
            errors=[]
        ))
        
        assert len(buffer) == 3
        recent = buffer.get_recent(count=3)
        
        # Message 0 should be gone
        messages = [e.message for e in recent]
        assert "Message 0" not in messages
        assert "Message 3" in messages


class TestGetRecent:
    """Test suite for get_recent() functionality"""
    
    def test_get_recent_default_count(self, populated_buffer):
        """
        GIVEN: Buffer with 5 entries
        WHEN: get_recent() is called without count
        THEN: Returns default 100 entries (or all if less)
        """
        recent = populated_buffer.get_recent()
        
        # Should return all 5 since buffer has < 100
        assert len(recent) == 5
    
    def test_get_recent_custom_count(self, populated_buffer):
        """
        GIVEN: Buffer with 5 entries
        WHEN: get_recent(count=2) is called
        THEN: Returns 2 most recent entries
        """
        recent = populated_buffer.get_recent(count=2)
        
        assert len(recent) == 2
        # Newest first
        assert recent[0].tag == "INFO"
        assert recent[1].tag == "WARN"
    
    def test_get_recent_newest_first(self, populated_buffer):
        """
        GIVEN: Buffer with multiple entries
        WHEN: get_recent() is called
        THEN: Entries are returned newest first
        """
        recent = populated_buffer.get_recent(count=5)
        
        # Verify order (newest to oldest)
        assert recent[0].timestamp == "2026-01-15T10:04:00Z"
        assert recent[4].timestamp == "2026-01-15T10:00:00Z"
    
    def test_get_recent_more_than_available(self, populated_buffer):
        """
        GIVEN: Buffer with 5 entries
        WHEN: get_recent(count=100) is called
        THEN: Returns all 5 available entries
        """
        recent = populated_buffer.get_recent(count=100)
        assert len(recent) == 5
    
    def test_get_recent_empty_buffer(self):
        """
        GIVEN: Empty buffer
        WHEN: get_recent() is called
        THEN: Returns empty list
        """
        buffer = LogBuffer()
        recent = buffer.get_recent()
        
        assert isinstance(recent, list)
        assert len(recent) == 0


class TestGetRecentWithFilter:
    """Test suite for get_recent() with filter function"""
    
    def test_get_recent_with_filter(self, populated_buffer):
        """
        GIVEN: Buffer with mixed log levels
        WHEN: get_recent() is called with error filter
        THEN: Returns only error entries
        """
        filter_fn = lambda entry: entry.level == "error"
        recent = populated_buffer.get_recent(count=10, filter_fn=filter_fn)
        
        assert len(recent) == 1
        assert recent[0].level == "error"
        assert recent[0].tag == "ERROR"
    
    def test_filter_by_tag(self, populated_buffer):
        """
        GIVEN: Buffer with various tags
        WHEN: Filtered by specific tag
        THEN: Returns only matching entries
        """
        filter_fn = lambda entry: entry.tag == "INFO"
        recent = populated_buffer.get_recent(filter_fn=filter_fn)
        
        assert len(recent) == 1
        assert recent[0].tag == "INFO"
    
    def test_filter_with_errors(self, populated_buffer):
        """
        GIVEN: Buffer with entries (some with error codes)
        WHEN: Filtered by entries with errors
        THEN: Returns only entries with error codes
        """
        filter_fn = lambda entry: len(entry.errors) > 0
        recent = populated_buffer.get_recent(filter_fn=filter_fn)
        
        assert len(recent) == 1
        assert "E_B01" in recent[0].errors
    
    def test_filter_no_matches(self, populated_buffer):
        """
        GIVEN: Buffer with entries
        WHEN: Filter matches nothing
        THEN: Returns empty list
        """
        filter_fn = lambda entry: entry.level == "critical"
        recent = populated_buffer.get_recent(filter_fn=filter_fn)
        
        assert len(recent) == 0


class TestSearch:
    """Test suite for search functionality"""
    
    def test_search_text_case_insensitive(self, populated_buffer):
        """
        GIVEN: Buffer with various messages
        WHEN: search() is called with text (case-insensitive)
        THEN: Returns all matching entries
        """
        results = populated_buffer.search("memory")
        
        assert len(results) == 1
        assert "Memory" in results[0].message
    
    def test_search_text_multiple_matches(self):
        """
        GIVEN: Buffer with multiple matching entries
        WHEN: search() is called
        THEN: Returns all matches
        """
        buffer = LogBuffer()
        buffer.add(LogEntry("2026-01-15T10:00:00Z", "TEST", "info", "Error occurred", "TEST: Error occurred", []))
        buffer.add(LogEntry("2026-01-15T10:01:00Z", "TEST", "info", "Normal message", "TEST: Normal message", []))
        buffer.add(LogEntry("2026-01-15T10:02:00Z", "TEST", "info", "Another error", "TEST: Another error", []))
        
        results = buffer.search("error")
        assert len(results) == 2
    
    def test_search_text_no_matches(self, populated_buffer):
        """
        GIVEN: Buffer with entries
        WHEN: search() with non-existent text
        THEN: Returns empty list
        """
        results = populated_buffer.search("nonexistent")
        
        assert isinstance(results, list)
        assert len(results) == 0
    
    def test_search_in_raw_field(self):
        """
        GIVEN: Buffer with entries
        WHEN: Search term exists in raw field but not message
        THEN: Entry is found
        """
        buffer = LogBuffer()
        buffer.add(LogEntry(
            "2026-01-15T10:00:00Z",
            "TEST",
            "info",
            "parsed part",
            "TEST: parsed part with extra raw data",
            []
        ))
        
        results = buffer.search("extra raw")
        assert len(results) == 1


class TestSearchRegex:
    """Test suite for regex search functionality"""
    
    def test_search_regex(self):
        """
        GIVEN: Buffer with error codes
        WHEN: search() with regex pattern
        THEN: Returns matching entries
        """
        buffer = LogBuffer()
        buffer.add(LogEntry("2026-01-15T10:00:00Z", "ERROR", "error", "E_B01 detected", "ERROR: E_B01 detected", ["E_B01"]))
        buffer.add(LogEntry("2026-01-15T10:01:00Z", "ERROR", "error", "E_B05 detected", "ERROR: E_B05 detected", ["E_B05"]))
        buffer.add(LogEntry("2026-01-15T10:02:00Z", "ERROR", "error", "E_A01 detected", "ERROR: E_A01 detected", ["E_A01"]))
        
        # Match E_B followed by digits
        results = buffer.search(r"E_B\d{2}", regex=True)
        
        assert len(results) == 2
        codes = [e.errors[0] for e in results if e.errors]
        assert "E_B01" in codes
        assert "E_B05" in codes
        assert "E_A01" not in codes
    
    def test_search_regex_invalid_pattern(self, populated_buffer):
        """
        GIVEN: Buffer with entries
        WHEN: search() with invalid regex
        THEN: Returns empty list (graceful handling)
        """
        results = populated_buffer.search("[invalid(regex", regex=True)
        
        assert isinstance(results, list)
        assert len(results) == 0
    
    def test_search_regex_complex_pattern(self):
        """
        GIVEN: Buffer with various messages
        WHEN: Complex regex pattern is used
        THEN: Correct matches are returned
        """
        buffer = LogBuffer()
        buffer.add(LogEntry("2026-01-15T10:00:00Z", "TEST", "info", "Address: 0x20000000", "TEST: Address: 0x20000000", []))
        buffer.add(LogEntry("2026-01-15T10:01:00Z", "TEST", "info", "Address: 0xABCDEF12", "TEST: Address: 0xABCDEF12", []))
        buffer.add(LogEntry("2026-01-15T10:02:00Z", "TEST", "info", "No address here", "TEST: No address here", []))
        
        # Match hex addresses
        results = buffer.search(r"0x[0-9A-F]{8}", regex=True)
        
        assert len(results) == 2


class TestClear:
    """Test suite for clear() functionality"""
    
    def test_clear(self, populated_buffer):
        """
        GIVEN: Buffer with 5 entries
        WHEN: clear() is called
        THEN: All entries are removed
        """
        assert len(populated_buffer) == 5
        
        populated_buffer.clear()
        
        assert len(populated_buffer) == 0
        recent = populated_buffer.get_recent()
        assert len(recent) == 0
    
    def test_clear_empty_buffer(self):
        """
        GIVEN: Empty buffer
        WHEN: clear() is called
        THEN: No error occurs (idempotent)
        """
        buffer = LogBuffer()
        buffer.clear()
        
        assert len(buffer) == 0
    
    def test_add_after_clear(self, populated_buffer):
        """
        GIVEN: Buffer cleared after having entries
        WHEN: New entry is added
        THEN: Entry is added successfully
        """
        populated_buffer.clear()
        
        new_entry = LogEntry(
            "2026-01-15T11:00:00Z",
            "TEST",
            "info",
            "After clear",
            "TEST: After clear",
            []
        )
        populated_buffer.add(new_entry)
        
        assert len(populated_buffer) == 1
        recent = populated_buffer.get_recent(count=1)
        assert recent[0].message == "After clear"


class TestEdgeCases:
    """Test suite for edge cases and boundary conditions"""
    
    def test_max_size_one(self):
        """
        GIVEN: Buffer with max_size=1
        WHEN: Multiple entries are added
        THEN: Only most recent entry is kept
        """
        buffer = LogBuffer(max_size=1)
        
        buffer.add(LogEntry("2026-01-15T10:00:00Z", "TEST", "info", "First", "TEST: First", []))
        buffer.add(LogEntry("2026-01-15T10:01:00Z", "TEST", "info", "Second", "TEST: Second", []))
        
        assert len(buffer) == 1
        recent = buffer.get_recent()
        assert recent[0].message == "Second"
    
    def test_get_recent_count_zero(self, populated_buffer):
        """
        GIVEN: Buffer with entries
        WHEN: get_recent(count=0) is called
        THEN: Returns empty list
        """
        recent = populated_buffer.get_recent(count=0)
        assert len(recent) == 0
    
    def test_search_empty_string(self, populated_buffer):
        """
        GIVEN: Buffer with entries
        WHEN: search("") is called
        THEN: Returns all entries (empty string matches all)
        """
        results = populated_buffer.search("")
        assert len(results) == 5
