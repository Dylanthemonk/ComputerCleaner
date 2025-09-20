#!/usr/bin/env python3
"""
Computer Cleaner - A desktop application to manage and close running applications and processes
to free up system resources without permanently deleting or uninstalling any software.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.app import ComputerCleanerApp

def main():
    app = ComputerCleanerApp()
    app.run()

if __name__ == "__main__":
    main()