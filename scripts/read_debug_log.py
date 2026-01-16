#!/usr/bin/env python
"""
Debug Log Reader
Reads and follows the server.log file to debug UART issues
"""

import time
import os
import sys

LOG_FILE = "server.log"

def follow(thefile):
    """Generator that yields new lines in a file"""
    thefile.seek(0, os.SEEK_END)
    while True:
        line = thefile.readline()
        if not line:
            time.sleep(0.1)
            continue
        yield line

def main():
    print(f"🔍 Monitoring {LOG_FILE} for debug logs...")
    print("Press Ctrl+C to stop")
    print("-" * 80)
    
    if not os.path.exists(LOG_FILE):
        print(f"⚠️  {LOG_FILE} not found yet. Waiting for server to start...")
        while not os.path.exists(LOG_FILE):
            time.sleep(1)
    
    try:
        with open(LOG_FILE, "r", encoding='utf-8') as logfile:
            # Print existing content first
            print(logfile.read(), end="")
            
            # Follow new content
            for line in follow(logfile):
                print(line, end="")
                sys.stdout.flush()
    except KeyboardInterrupt:
        print("\nStopped monitoring.")

if __name__ == "__main__":
    main()
