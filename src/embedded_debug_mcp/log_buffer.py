"""
Log Buffer Module

This module implements a circular buffer for storing recent log entries.
"""

import re
from collections import deque
from dataclasses import dataclass
from typing import Callable, Optional


@dataclass
class LogEntry:
    """Log entry data structure"""
    timestamp: str  # ISO8601
    tag: str
    level: str  # "debug" | "info" | "warning" | "error"
    message: str
    raw: str
    errors: list[str]


class LogBuffer:
    """
    Circular buffer for storing recent log entries.
    """
    
    def __init__(self, max_size: int = 10000):
        """
        Initialize circular buffer.
        
        Args:
            max_size: Maximum number of entries to store
        """
        self._buffer: deque[LogEntry] = deque(maxlen=max_size)
    
    def add(self, entry: LogEntry) -> None:
        """
        Add log entry to buffer. Oldest entries are automatically evicted when full.
        
        Args:
            entry: LogEntry to add
        """
        self._buffer.append(entry)
    
    def get_recent(
        self,
        count: int = 100,
        filter_fn: Optional[Callable[[LogEntry], bool]] = None
    ) -> list[LogEntry]:
        """
        Get recent N entries with optional filter.
        
        Args:
            count: Number of entries to retrieve
            filter_fn: Optional filter function
            
        Returns:
            List of recent log entries (newest first)
        """
        # Get entries from buffer (newest to oldest)
        entries = list(reversed(self._buffer))
        
        # Apply filter if provided
        if filter_fn:
            entries = [entry for entry in entries if filter_fn(entry)]
        
        # Return up to count entries
        return entries[:count]
    
    def search(self, query: str, regex: bool = False) -> list[LogEntry]:
        """
        Search logs by text or regex pattern.
        
        Args:
            query: Search query
            regex: Whether to use regex matching
            
        Returns:
            List of matching log entries
        """
        if regex:
            # Regex search
            try:
                pattern = re.compile(query)
                return [
                    entry for entry in self._buffer
                    if pattern.search(entry.message) or pattern.search(entry.raw)
                ]
            except re.error:
                # Invalid regex pattern, return empty list
                return []
        else:
            # Text search (case-insensitive)
            query_lower = query.lower()
            return [
                entry for entry in self._buffer
                if query_lower in entry.message.lower() or query_lower in entry.raw.lower()
            ]
    
    def clear(self) -> None:
        """
        Clear all entries.
        """
        self._buffer.clear()
    
    def __len__(self) -> int:
        """
        Return number of entries.
        """
        return len(self._buffer)

