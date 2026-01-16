"""
Log Parser Module

This module parses log lines and detects error codes.
"""

import re
from datetime import datetime, timezone

from .log_buffer import LogEntry
from .error_registry import ErrorRegistry


class LogParser:
    """
    Parses log lines and detects error codes.
    """
    
    def __init__(self, error_registry: ErrorRegistry):
        """
        Initialize log parser.
        
        Args:
            error_registry: ErrorRegistry instance for error lookup
        """
        self._error_registry = error_registry
        # Compile regex pattern for error code detection: E_[A-Z0-9_]+
        self._error_pattern = re.compile(r'E_[A-Z0-9_]+')
    
    def parse_line(self, raw_line: str) -> LogEntry:
        """
        Parse raw log line into LogEntry.
        
        Args:
            raw_line: Raw log line from device
            
        Returns:
            Parsed LogEntry
        """
        # Parse TAG: message format
        # Split on first ':' to extract tag and message
        if ':' in raw_line:
            parts = raw_line.split(':', 1)
            tag = parts[0].strip()
            message = parts[1].strip()
        else:
            # Malformed line - use entire line as message with UNKNOWN tag
            tag = "UNKNOWN"
            message = raw_line.strip()
        
        # Detect error codes in message
        errors = self.detect_errors(message)
        
        # Infer log level
        level = self.infer_level(message, errors)
        
        # Create timestamp in ISO8601 format
        timestamp = datetime.now(timezone.utc).isoformat()
        
        # Create and return LogEntry
        return LogEntry(
            timestamp=timestamp,
            tag=tag,
            level=level,
            message=message,
            raw=raw_line,
            errors=errors
        )
    
    def detect_errors(self, message: str) -> list[str]:
        """
        Detect error codes in message.
        
        Args:
            message: Log message string
            
        Returns:
            List of detected error codes
        """
        # Find all matches of E_[A-Z0-9_]+ pattern
        matches = self._error_pattern.findall(message)
        return matches
    
    def infer_level(self, message: str, errors: list[str]) -> str:
        """
        Infer log level from message content.
        
        Args:
            message: Log message string
            errors: List of detected error codes
            
        Returns:
            Log level ("debug" | "info" | "warning" | "error")
        """
        # Rule 1: Has error codes → "error"
        if errors:
            return "error"
        
        # Rule 2: Contains "error" (case-insensitive) → "error"
        if "error" in message.lower():
            return "error"
        
        # Rule 3: Contains "warn" → "warning"
        if "warn" in message.lower():
            return "warning"
        
        # Default → "debug"
        return "debug"

