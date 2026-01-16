"""
Background tasks for MCP Server
"""
import asyncio
import logging
from .serial_manager import SerialManager
from .log_parser import LogParser
from .log_buffer import LogBuffer

logger = logging.getLogger(__name__)

async def log_reader_task(serial_mgr: SerialManager, parser: LogParser, buffer: LogBuffer):
    """
    Background task to read and parse logs from serial device.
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
                        
                        # Log errors at higher level if needed
                        if entry.errors:
                            logger.warn(f"Error detected: {entry.errors}")
                
                # Small delay to prevent CPU spinning
                await asyncio.sleep(0.01)
                
            except asyncio.CancelledError:
                logger.info("Log reader task cancelled")
                raise
                
            except Exception as e:
                logger.error(f"Error in log reader task: {e}")
                await asyncio.sleep(1.0)
                
    except asyncio.CancelledError:
        logger.info("Log reader task shutdown complete")
        raise
    except Exception as e:
        logger.error(f"Fatal error in log reader task: {e}")
        raise
