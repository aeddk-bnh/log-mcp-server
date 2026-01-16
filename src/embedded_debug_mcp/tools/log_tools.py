"""
Log Tools Module

This module implements MCP tools for log retrieval and search.
"""

from dataclasses import asdict
from embedded_debug_mcp import singleton


@singleton.mcp.tool()
async def get_recent_logs(count: int = 100, filter: str | None = None) -> dict:
    """
    Get recent log entries.
    
    Args:
        count: Number of entries to retrieve (default: 100)
        filter: Optional filter criteria (e.g., "level:error", "tag:PAYMENT")
        
    Returns:
        Dict with log entries
    """
    try:
        # Parse filter parameter
        filter_fn = None
        if filter:
            if filter.startswith("level:"):
                # Filter by level: "level:error"
                level = filter.split(":", 1)[1]
                filter_fn = lambda e: e.level == level
            elif filter.startswith("tag:"):
                # Filter by tag: "tag:PAYMENT"
                tag = filter.split(":", 1)[1]
                filter_fn = lambda e: e.tag == tag
        
        # Get recent logs with optional filter
        logs = singleton.log_buffer.get_recent(count, filter_fn)
        
        # Check connection status to help user diagnose empty logs
        status = singleton.serial_manager.get_status()
        
        import logging
        logging.getLogger(__name__).info(f"TOOL get_recent_logs: SerialManager ID: {id(singleton.serial_manager)}, LogBuffer ID: {id(singleton.log_buffer)}")
        
        return {
            "success": True,
            "connected": status.connected,
            "port": status.port if status.connected else None,
            "count": len(logs),
            "logs": [asdict(log) for log in logs],
            "warning": "Device not connected. Logs may be empty." if not status.connected else None
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to get recent logs: {str(e)}"
        }


@singleton.mcp.tool()
async def search_logs(query: str, regex: bool = False) -> dict:
    """
    Search in log buffer.
    
    Args:
        query: Search query string
        regex: Whether to use regex matching (default: False)
        
    Returns:
        Dict with matching log entries
    """
    try:
        # Search logs using LogBuffer
        results = singleton.log_buffer.search(query, regex)
        
        return {
            "success": True,
            "count": len(results),
            "logs": [asdict(log) for log in results]
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Search failed: {str(e)}"
        }


@singleton.mcp.tool()
async def get_errors(since: str | None = None) -> dict:
    """
    Get detected errors.
    
    Args:
        since: Optional ISO8601 timestamp to filter errors after
        
    Returns:
        Dict with error log entries
    """
    try:
        # Filter logs where errors list is not empty
        filter_fn = lambda e: len(e.errors) > 0
        
        # Get all entries with errors
        error_logs = singleton.log_buffer.get_recent(count=10000, filter_fn=filter_fn)
        
        # Apply timestamp filter if provided
        if since:
            error_logs = [log for log in error_logs if log.timestamp >= since]
        
        return {
            "success": True,
            "count": len(error_logs),
            "logs": [asdict(log) for log in error_logs]
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to get errors: {str(e)}"
        }


@singleton.mcp.tool()
async def clear_log_buffer() -> dict:
    """
    Clear internal log buffer.
    
    Returns:
        Dict with success status
    """
    try:
        # Clear the log buffer
        singleton.log_buffer.clear()
        
        return {
            "success": True,
            "message": "Log buffer cleared"
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to clear log buffer: {str(e)}"
        }

