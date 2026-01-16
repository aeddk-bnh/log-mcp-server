"""
MCP Server Module

Main entry point for the Embedded Debug MCP Server.
Coordinates all components and provides MCP interface for embedded device debugging.
"""

import asyncio
import logging
from pathlib import Path
from fastmcp import FastMCP

from .singleton import (
    mcp, init_globals,
    error_registry, log_buffer, log_parser, serial_manager
)
from .serial_manager import SerialManager
from .log_parser import LogParser
from .log_buffer import LogBuffer

# Configure logging
# We add a FileHandler to debug issues when running via fastmcp
logging.basicConfig(
    level=logging.INFO, # Root logger at INFO to supress fakeredis/docket debug noise
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("server.log", mode='w', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
# Set our app logging to DEBUG explicitly
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Also ensure serial_manager gets DEBUG logs
logging.getLogger("embedded_debug_mcp.serial_manager").setLevel(logging.DEBUG)

# FORCE SILENCE noisy libraries that ignore root config or are re-configured by fastmcp
logging.getLogger("fakeredis").setLevel(logging.WARNING)
logging.getLogger("docket").setLevel(logging.WARNING)
logging.getLogger("asyncio").setLevel(logging.WARNING)


def create_server() -> FastMCP:
    """
    Create and configure MCP server.
    
    Initializes all service components and registers tools, resources, and prompts.
    
    Returns:
        Configured FastMCP instance
    """
    logger.info("Initializing Embedded Debug MCP Server...")
    
    # Initialize core services via singleton module
    config_path = Path("config/error_codes.yaml")
    init_globals(config_path=str(config_path))
    
    logger.info(f"Global services initialized. SerialManager ID: {id(serial_manager)}, LogBuffer ID: {id(log_buffer)}")
    
    # Import and register tool modules
    # These modules have their own @mcp.tool() decorators that auto-register
    # to the shared mcp instance in singleton.py
    from .tools import serial_tools, log_tools, memory_tools
    logger.info("Serial tools registered")
    logger.info("Log tools registered")
    logger.info("Memory tools registered")
    
    # Import and register resource modules
    from .resources import device_resources
    logger.info("Device resources registered")
    
    # Import and register prompt modules
    from .prompts import debug_prompts
    logger.info("Debug prompts registered")
    
    logger.info("MCP Server initialization complete")

    logger.info("MCP Server initialization complete")

    return mcp


async def log_reader_task(serial_mgr: SerialManager, parser: LogParser, buffer: LogBuffer):
    """
    Background task to read and parse logs from serial device.
    
    Continuously reads lines from the serial device, parses them,
    and adds them to the log buffer. Handles disconnections gracefully.
    
    Args:
        serial_mgr: SerialManager instance
        parser: LogParser instance
        buffer: LogBuffer instance
    """
    logger.info("Log reader task started")
    
    try:
        while True:
            try:
                # Check if device is connected
                status = serial_mgr.get_status()
                
                if status.connected:
                    # Read line from device
                    line = await serial_mgr.read_line()
                    
                    if line:
                        # Parse the line
                        entry = parser.parse_line(line)
                        
                        # Add to buffer
                        buffer.add(entry)
                        
                        # Log errors at higher level
                        if entry.errors:
                            logger.warning(f"Error detected: {entry.errors} - {entry.message}")
                
                # Small delay to prevent CPU spinning
                await asyncio.sleep(0.01)
                
            except asyncio.CancelledError:
                # Task is being cancelled, break gracefully
                logger.info("Log reader task cancelled")
                raise
                
            except Exception as e:
                # Log error but continue running
                logger.error(f"Error in log reader task: {e}")
                await asyncio.sleep(1.0)  # Wait longer on error
                
    except asyncio.CancelledError:
        logger.info("Log reader task shutdown complete")
        raise
    except Exception as e:
        logger.error(f"Fatal error in log reader task: {e}")
        raise # Ensure the task logs fatal errors


async def main():
    """
    Main entry point.
    
    Creates the server, starts background tasks, and runs the MCP server.
    Handles graceful shutdown on cancellation.
    """
    logger.info("Starting Embedded Debug MCP Server...")
    
    # Create and configure server
    server = create_server()
    
    # Access globals from singleton module
    # Note: init_globals was called in create_server
    from .singleton import serial_manager, log_parser, log_buffer
    
    # Start background log reader task
    reader_task = asyncio.create_task(
        log_reader_task(serial_manager, log_parser, log_buffer)
    )
    
    try:
        # Run MCP server (blocks until shutdown)
        logger.info("MCP Server running. Press Ctrl+C to stop.")
        await server.run()
        
    except KeyboardInterrupt:
        logger.info("Received shutdown signal")
        
    finally:
        # Cancel background task
        logger.info("Shutting down...")
        reader_task.cancel()
        
        try:
            await reader_task
        except asyncio.CancelledError:
            pass
        except Exception as e:
            logger.error(f"Error during task shutdown: {e}")
        
        # Disconnect from device if connected
        if serial_manager and serial_manager.get_status().connected:
            await serial_manager.disconnect()
            logger.info("Disconnected from device")
        
        logger.info("Shutdown complete")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
