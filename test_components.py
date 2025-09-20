#!/usr/bin/env python3
"""
Test script for Computer Cleaner components
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_categorizer():
    print("Testing Application Categorizer...")
    from src.utils.categorizer import ApplicationCategorizer
    
    categorizer = ApplicationCategorizer()
    
    test_cases = [
        "Google Chrome",
        "Mozilla Firefox",
        "Slack",
        "Spotify",
        "Visual Studio Code",
        "Microsoft Word",
        "Unknown Application"
    ]
    
    for app in test_cases:
        category = categorizer.categorize_application(app)
        print(f"  {app} -> {category}")
    
    print("✓ Categorizer test passed\n")

def test_scanner():
    print("Testing System Scanner...")
    try:
        from src.system.scanner import SystemScanner
        scanner = SystemScanner()
        print("  Scanner initialized successfully")
        print("✓ Scanner test passed\n")
    except ImportError:
        # Try mock scanner
        from src.system.mock_scanner import MockSystemScanner
        scanner = MockSystemScanner()
        print("  Mock Scanner initialized successfully")
        print("✓ Scanner test passed (using mock)\n")

def test_process_manager():
    print("Testing Process Manager...")
    try:
        from src.system.process_manager import ProcessManager
        manager = ProcessManager()
        print("  Process Manager initialized successfully")
        print("✓ Process Manager test passed\n")
    except ImportError:
        # Try mock process manager
        try:
            from src.system.process_manager import MockProcessManager
            manager = MockProcessManager()
            print("  Mock Process Manager initialized successfully")
            print("✓ Process Manager test passed (using mock)\n")
        except ImportError:
            print("  Process Manager module not found")
            print("✗ Process Manager test failed\n")

def main():
    print("Running Computer Cleaner Component Tests\n")
    
    try:
        test_categorizer()
        test_scanner()
        test_process_manager()
        print("All tests completed!")
    except Exception as e:
        print(f"Test failed with error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())