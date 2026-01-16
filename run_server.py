#!/usr/bin/env python
"""
Wrapper script to run MCP server properly
This fixes the "attempted relative import" error when running from IDE
"""

import sys
import os
from pathlib import Path

# Get project root directory (where this script is located)
project_root = Path(__file__).parent.resolve()

# Change working directory to project root
# This ensures config files are found with relative paths
os.chdir(project_root)

# Add src to Python path
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

# Now import and run
# Now import and run
from embedded_debug_mcp.server import create_server
from embedded_debug_mcp import singleton

# Create server globally (initializes everything)
# This MUST be a global variable named 'mcp', 'server', or 'app' for the mcp CLI to find it
mcp = create_server()

if __name__ == "__main__":
    # Run the MCP server (this will block until interrupted)
    singleton.mcp.run()
