"""
Singleton Module

Holds shared instances for the MCP server to ensure all modules
(server, tools, resources, prompts) operate on the same state.
"""

from fastmcp import FastMCP
from .log_buffer import LogBuffer
from .serial_manager import SerialManager
from .error_registry import ErrorRegistry
from .log_parser import LogParser

from .lifespan import server_lifespan

# Main MCP Server instance
mcp = FastMCP("embedded-debug-mcp", lifespan=server_lifespan)

# Global dependencies
# These will be initialized by the server startup process
serial_manager: SerialManager = SerialManager()
log_buffer: LogBuffer = None
error_registry: ErrorRegistry = None
log_parser: LogParser = None

def init_globals(buffer_size=10000, config_path="config/error_codes.yaml"):
    """Initialize global components"""
    global log_buffer, error_registry, log_parser, serial_manager
    
    # SerialManager is already instantiated but we can re-init if needed
    # (Existing instance is fine)
    
    log_buffer = LogBuffer(max_size=buffer_size)
    error_registry = ErrorRegistry(config_path)
    log_parser = LogParser(error_registry)
