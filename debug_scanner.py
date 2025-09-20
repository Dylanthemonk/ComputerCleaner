#!/usr/bin/env python3
"""
Debug script to see what the scanner is actually detecting on this system
"""

import sys
import os
import psutil

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def debug_processes():
    print("Computer Cleaner - Debug Scanner")
    print("=" * 40)
    print("This script shows exactly what processes are running on your system")
    print("and how they are being categorized by the scanner.\n")
    
    # Import the scanner components
    try:
        from src.system.scanner import SystemScanner
        from src.utils.categorizer import ApplicationCategorizer
        
        scanner = SystemScanner()
        categorizer = ApplicationCategorizer()
        
        print("All Running Processes:")
        print("-" * 25)
        
        # Get all running processes with basic info
        all_processes = []
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                all_processes.append({
                    'pid': proc.info['pid'],
                    'name': proc.info['name']
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                continue
        
        # Sort by name for easier viewing
        all_processes.sort(key=lambda x: x['name'].lower())
        
        # Display all processes
        for i, process in enumerate(all_processes[:50], 1):  # Show first 50 processes
            print(f"{i:3d}. PID: {process['pid']:6d} | Name: {process['name']}")
        
        if len(all_processes) > 50:
            print(f"... and {len(all_processes) - 50} more processes")
        
        print(f"\nTotal processes found: {len(all_processes)}\n")
        
        # Now show how the scanner categorizes them
        print("Scanner Categorization:")
        print("-" * 25)
        
        categorized = scanner.scan_running_processes()
        
        # Show categorized processes
        total_categorized = 0
        for category, apps in categorized.items():
            if apps:  # Only show categories with apps
                print(f"\n{category}:")
                for app in apps:
                    tab_info = f" ({app.get('tab_count', 0)} tabs)" if 'tab_count' in app else ""
                    print(f"  - {app['name']} ({app['process_count']} processes{tab_info})")
                    total_categorized += app['process_count']
        
        # Show "Other" category in detail
        if "Other" in categorized and categorized["Other"]:
            print(f"\nOther Processes (detailed view):")
            print("These processes were not categorized and may be system processes:")
            for app in categorized["Other"][:20]:  # Show first 20
                print(f"  - {app['name']} ({app['process_count']} processes)")
            
            if len(categorized["Other"]) > 20:
                print(f"  ... and {len(categorized['Other']) - 20} more")
        
        print(f"\nSummary:")
        print(f"Total processes scanned: {len(all_processes)}")
        print(f"Total processes categorized: {total_categorized}")
        print(f"Processes in 'Other' category: {sum(app['process_count'] for app in categorized.get('Other', []))}")
        
        # Show what the user would see in the actual application
        print(f"\nWhat the user sees:")
        print("-" * 20)
        
        # Filter out system processes and focus on user applications
        user_apps = {}
        user_categories = ["Browsers", "Communication Apps", "Media Players", "Office Apps", 
                          "Development Tools", "Graphics & Design", "Games"]
        
        for category, apps in categorized.items():
            if category in user_categories and apps:
                user_apps[category] = apps
        
        if not user_apps:
            print("No user applications found running.")
            print("Most processes are system processes that shouldn't be closed.")
        else:
            print(f"Found {sum(len(apps) for apps in user_apps.values())} user application types:")
            for category, apps in user_apps.items():
                print(f"\n{category}:")
                for app in apps:
                    tab_info = f" ({app.get('tab_count', 0)} tabs)" if 'tab_count' in app and app['tab_count'] > 0 else ""
                    print(f"  - {app['name']} ({app['process_count']} processes{tab_info})")
        
        return 0
        
    except ImportError as e:
        print(f"Error importing components: {e}")
        print("psutil may not be installed.")
        print("Try running: pip install psutil")
        return 1
    except Exception as e:
        print(f"Error scanning processes: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(debug_processes())