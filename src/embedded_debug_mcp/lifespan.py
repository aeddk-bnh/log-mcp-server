"""
Lifespan management for MCP Server
"""
import contextlib
import asyncio
import logging
from .tasks import log_reader_task

logger = logging.getLogger(__name__)

@contextlib.asynccontextmanager
async def server_lifespan(server):
    """
    Lifespan context manager for FastMCP server.
    Handles startup (background tasks, auto-connect) and shutdown.
    """
    logger.info("🚀 LIFESPAN: Server starting up...")
    
    # Import singleton here to access globals
    from . import singleton
    
    # 1. Start Log Reader Task
    logger.info("Starting background log reader task...")
    singleton.reader_task = asyncio.create_task(
        log_reader_task(singleton.serial_manager, singleton.log_parser, singleton.log_buffer)
    )
    
    # 2. Auto-Connect to Device
    logger.info("Scanning for devices to auto-connect...")
    try:
        ports = await singleton.serial_manager.list_ports()
        target_port = None
        
        # Simple heuristic priority
        for port in ports:
            desc = port.description.upper()
            
            # Prefer USB Serial
            if "USB" in desc or "SERIAL" in desc:
                # Avoid known debug probes if needed
                if "JLINK" not in desc:
                    target_port = port.device
                    break
        
        # Fallback to first available if simple match failed but ports exist
        if not target_port and ports:
             target_port = ports[0].device

        if target_port:
            logger.info(f"🔌 Auto-connecting to {target_port}...")
            success = await singleton.serial_manager.connect(target_port)
            if success:
                logger.info(f"✅ Successfully auto-connected to {target_port}")
            else:
                logger.error(f"❌ Failed to auto-connect to {target_port}")
        else:
            logger.warning("⚠️ No suitable serial ports found for auto-connect")
            
    except Exception as e:
        logger.error(f"❌ Error during auto-connect: {e}")

    try:
        yield
    finally:
        logger.info("🛑 LIFESPAN: Server shutting down...")
        
        # Cancel background task
        if hasattr(singleton, 'reader_task'):
            singleton.reader_task.cancel()
            try:
                await singleton.reader_task
            except asyncio.CancelledError:
                pass
        
        # Disconnect device
        if singleton.serial_manager.get_status().connected:
            await singleton.serial_manager.disconnect()
            logger.info("Disconnected from device")
