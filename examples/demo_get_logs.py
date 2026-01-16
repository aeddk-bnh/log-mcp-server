#!/usr/bin/env python
"""
Demo: Get Logs using MCP Server
Demonstrates how the get_recent_logs tool works
"""

import sys
import asyncio
from pathlib import Path
from datetime import datetime

# Add src to Python path
project_root = Path(__file__).parent.resolve()
src_path = project_root / "src"
sys.path.insert(0, str(src_path))


async def add_sample_logs():
    """Add some sample log entries to demonstrate"""
    from embedded_debug_mcp.singleton import log_buffer, log_parser
    
    # Sample log lines (as if from embedded device)
    sample_logs = [
        "[2026-01-15 16:40:00] SYSTEM: Device initialized",
        "[2026-01-15 16:40:01] UART: COM10 opened at 115200 baud",
        "[2026-01-15 16:40:02] APP: Starting main application",
        "[2026-01-15 16:40:03] PAYMENT: Payment module ready",
        "[2026-01-15 16:40:05] PRINTER: Checking printer status",
        "[2026-01-15 16:40:06] PRINTER: E_B05 - Paper jam detected",
        "[2026-01-15 16:40:07] ERROR: Failed to print receipt",
        "[2026-01-15 16:40:08] SYSTEM: Entering error recovery mode",
        "[2026-01-15 16:40:10] PRINTER: User cleared paper jam",
        "[2026-01-15 16:40:11] PRINTER: Status OK",
        "[2026-01-15 16:40:12] APP: Resuming normal operation",
        "[2026-01-15 16:40:15] PAYMENT: Processing transaction #1234",
        "[2026-01-15 16:40:16] NETWORK: Connecting to server",
        "[2026-01-15 16:40:17] NETWORK: E_NET01 - Connection timeout",
        "[2026-01-15 16:40:18] ERROR: Network error during transaction",
        "[2026-01-15 16:40:20] SYSTEM: Retrying connection...",
        "[2026-01-15 16:40:22] NETWORK: Connected successfully",
        "[2026-01-15 16:40:23] PAYMENT: Transaction completed",
        "[2026-01-15 16:40:24] PRINTER: Printing receipt",
        "[2026-01-15 16:40:25] SYSTEM: All systems operational",
    ]
    
    print("📝 Adding sample log entries to buffer...\n")
    
    for log_line in sample_logs:
        entry = log_parser.parse_line(log_line)
        log_buffer.add(entry)
    
    print(f"✅ Added {len(sample_logs)} log entries\n")


async def demo_get_recent_logs():
    """Demo: Get recent logs"""
    from embedded_debug_mcp.singleton import log_buffer
    
    print("="*80)
    print("🔧 MCP TOOL: get_recent_logs(count=20)")
    print("="*80)
    print()
    
    # Get recent logs
    logs = log_buffer.get_recent(count=20)
    
    if logs:
        print(f"📋 Showing {len(logs)} most recent log entries:\n")
        print("-"*80)
        
        for i, log in enumerate(logs, 1):
            # Format timestamp
            ts = log.timestamp.strftime("%H:%M:%S") if isinstance(log.timestamp, datetime) else log.timestamp
            
            # Color code by level
            level_icon = {
                "INFO": "ℹ️ ",
                "WARNING": "⚠️ ",
                "ERROR": "❌",
                "DEBUG": "🔍"
            }.get(log.level, "  ")
            
            # Show errors in red
            error_indicator = f" [{log.errors}]" if log.errors else ""
            
            print(f"{i:2}. [{ts}] {level_icon} {log.tag}: {log.message}{error_indicator}")
        
        print("-"*80)
    else:
        print("⚠️  No logs available (device not connected)")


async def demo_search_logs():
    """Demo: Search logs"""
    from embedded_debug_mcp.singleton import log_buffer
    
    print("\n")
    print("="*80)
    print("🔧 MCP TOOL: search_logs(query='error', regex=False)")
    print("="*80)
    print()
    
    # Search for errors
    all_logs = log_buffer.get_recent(count=100)
    error_logs = [log for log in all_logs if 'error' in log.message.lower() or 'error' in log.tag.lower()]
    
    if error_logs:
        print(f"🔍 Found {len(error_logs)} log entries containing 'error':\n")
        print("-"*80)
        
        for i, log in enumerate(error_logs, 1):
            ts = log.timestamp.strftime("%H:%M:%S") if isinstance(log.timestamp, datetime) else log.timestamp
            error_indicator = f" [{log.errors}]" if log.errors else ""
            print(f"{i}. [{ts}] ❌ {log.tag}: {log.message}{error_indicator}")
        
        print("-"*80)
    else:
        print("✅ No error logs found")


async def demo_get_errors_only():
    """Demo: Get only entries with error codes"""
    from embedded_debug_mcp.singleton import log_buffer
    
    print("\n")
    print("="*80)
    print("🔧 MCP TOOL: get_errors()")
    print("="*80)
    print()
    
    # Get all logs and filter for errors
    all_logs = log_buffer.get_recent(count=100)
    error_entries = [log for log in all_logs if log.errors]
    
    if error_entries:
        print(f"⚠️  Found {len(error_entries)} entries with error codes:\n")
        print("-"*80)
        
        for i, log in enumerate(error_entries, 1):
            ts = log.timestamp.strftime("%H:%M:%S") if isinstance(log.timestamp, datetime) else log.timestamp
            print(f"{i}. [{ts}] ERROR CODE: {log.errors}")
            print(f"   Tag: {log.tag}")
            print(f"   Message: {log.message}")
            print()
        
        print("-"*80)
    else:
        print("✅ No error codes detected in logs")


async def demo_filter_by_tag():
    """Demo: Filter logs by tag"""
    from embedded_debug_mcp.singleton import log_buffer
    
    print("\n")
    print("="*80)
    print("🔧 MCP TOOL: get_recent_logs(filter='tag:PRINTER')")
    print("="*80)
    print()
    
    # Get all logs and filter by tag
    all_logs = log_buffer.get_recent(count=100)
    printer_logs = [log for log in all_logs if log.tag == "PRINTER"]
    
    if printer_logs:
        print(f"🖨️  Found {len(printer_logs)} PRINTER log entries:\n")
        print("-"*80)
        
        for i, log in enumerate(printer_logs, 1):
            ts = log.timestamp.strftime("%H:%M:%S") if isinstance(log.timestamp, datetime) else log.timestamp
            error_indicator = f" [{log.errors}]" if log.errors else ""
            print(f"{i}. [{ts}] {log.message}{error_indicator}")
        
        print("-"*80)
    else:
        print("⚠️  No PRINTER logs found")


async def demo_log_statistics():
    """Demo: Show log statistics"""
    from embedded_debug_mcp.singleton import log_buffer
    
    print("\n")
    print("="*80)
    print("📊 LOG STATISTICS")
    print("="*80)
    print()
    
    all_logs = log_buffer.get_recent(count=100)
    
    # Count by tag
    tag_counts = {}
    error_count = 0
    
    for log in all_logs:
        tag_counts[log.tag] = tag_counts.get(log.tag, 0) + 1
        if log.errors:
            error_count += 1
    
    print(f"Total log entries: {len(all_logs)}")
    print(f"Entries with errors: {error_count}")
    print()
    print("Logs by tag:")
    print("-"*40)
    
    for tag, count in sorted(tag_counts.items(), key=lambda x: x[1], reverse=True):
        bar = "█" * (count * 2)
        print(f"  {tag:12s} │ {bar} {count}")
    
    print("-"*40)


async def main():
    """Run all log demos"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║       🚀 MCP SERVER - LOG TOOLS DEMO                              ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    print()
    
    # Initialize
    from embedded_debug_mcp.singleton import init_globals
    init_globals(config_path="config/error_codes.yaml")
    
    try:
        # Add sample logs first
        await add_sample_logs()
        
        # Demo various log tools
        await demo_get_recent_logs()
        await demo_search_logs()
        await demo_get_errors_only()
        await demo_filter_by_tag()
        await demo_log_statistics()
        
        print("\n")
        print("="*80)
        print("✅ DEMO COMPLETE!")
        print("="*80)
        print()
        print("💡 In Antigravity IDE, you can use:")
        print("   • 'Lấy 50 dòng log gần nhất'")
        print("   • 'Tìm logs có chứa error'")
        print("   • 'Lấy tất cả các lỗi từ logs'")
        print("   • 'Lọc logs theo tag PRINTER'")
        print()
        
    except Exception as e:
        print(f"\n❌ Demo error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
