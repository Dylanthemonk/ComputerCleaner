#!/usr/bin/env python3
"""
Test script to see what processes are actually running on the system
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    print("Computer Cleaner - Real Process Scanner")
    print("=" * 40)
    
    # Try to import the real scanner
    try:
        from src.system.scanner import SystemScanner
        scanner = SystemScanner()
        print("Using real system scanner...")
        
        # Scan processes
        print("\nScanning running processes...")
        process_data = scanner.scan_running_processes()
        
        if not process_data:
            print("No processes found or access denied.")
            return 1
            
        print("\nRunning Applications:")
        print("-" * 20)
        
        total_apps = 0
        for category, apps in process_data.items():
            if apps:  # Only show categories with apps
                print(f"\n{category}:")
                for app in apps:
                    total_apps += 1
                    tab_info = f" ({app.get('tab_count', 0)} tabs)" if 'tab_count' in app and app['tab_count'] > 0 else ""
                    print(f"  {app['name']} ({app['process_count']} processes{tab_info})")
        
        if total_apps == 0:
            print("No categorized applications found.")
            
        return 0
        
    except ImportError as e:
        print(f"Error importing scanner: {e}")
        print("psutil may not be installed.")
        return 1
    except Exception as e:
        print(f"Error scanning processes: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())