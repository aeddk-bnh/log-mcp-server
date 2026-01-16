"""
Device Resources Module

This module implements MCP resources for device state.
"""

import json
from dataclasses import asdict

from .. import singleton


@singleton.mcp.resource("device://status")
async def get_device_status_resource() -> str:
    """
    Get device connection status as JSON.
    
    Returns:
        JSON string with connection status
    """
    try:
        status = singleton.serial_manager.get_status()
        return json.dumps(asdict(status), indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)}, indent=2)


@singleton.mcp.resource("device://logs/recent")
async def get_recent_logs_resource() -> str:
    """
    Get recent 100 logs as JSON.
    
    Returns:
        JSON string with recent log entries
    """
    try:
        logs = singleton.log_buffer.get_recent(count=100)
        # Convert LogEntry objects to dicts
        log_dicts = [asdict(log) for log in logs]
        return json.dumps({
            "count": len(log_dicts),
            "logs": log_dicts
        }, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)}, indent=2)


@singleton.mcp.resource("device://logs/errors")
async def get_error_logs_resource() -> str:
    """
    Get error logs only as JSON.
    
    Returns:
        JSON string with error log entries
    """
    try:
        # Filter logs where errors list is not empty
        filter_fn = lambda entry: len(entry.errors) > 0
        error_logs = singleton.log_buffer.get_recent(count=10000, filter_fn=filter_fn)
        
        # Convert to dicts
        log_dicts = [asdict(log) for log in error_logs]
        return json.dumps({
            "count": len(log_dicts),
            "logs": log_dicts
        }, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)}, indent=2)


@singleton.mcp.resource("device://errors/registry")
async def get_error_registry_resource() -> str:
    """
    Get all known error codes as JSON.
    
    Returns:
        JSON string with error code registry
    """
    try:
        all_errors = singleton.error_registry.get_all()
        # Convert ErrorInfo objects to dicts
        error_dicts = {
            code: asdict(info)
            for code, info in all_errors.items()
        }
        return json.dumps({
            "count": len(error_dicts),
            "errors": error_dicts
        }, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)}, indent=2)

