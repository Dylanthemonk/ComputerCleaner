#!/usr/bin/env python3
"""
Text-based version of Computer Cleaner for demonstration purposes
when GUI is not available
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    print("Computer Cleaner - Text Mode")
    print("=" * 30)
    
    # Import components
    try:
        from src.system.mock_scanner import MockSystemScanner
        from src.system.process_manager import ProcessManager
        from src.utils.categorizer import ApplicationCategorizer
    except ImportError as e:
        print(f"Error importing components: {e}")
        return 1
    
    # Initialize components
    scanner = MockSystemScanner()
    process_manager = ProcessManager()
    categorizer = ApplicationCategorizer()
    
    print("\nWelcome to Computer Cleaner!")
    print("This is a text-based demonstration of the application.")
    
    # Simulate login
    print("\nPlease log in:")
    username = "demo_user"
    password = "demo_password"
    print(f"Username: {username}")
    print(f"Password: {'*' * len(password)}")
    
    if username and password:
        print(f"\nWelcome, {username}!")
    else:
        print("\nLogin failed. Exiting.")
        return 1
    
    # Simulate scanning
    print("\nScanning running applications...")
    process_data = scanner.scan_running_processes()
    
    print("\nRunning Applications:")
    print("-" * 20)
    
    app_list = []
    app_counter = 1
    
    for category, apps in process_data.items():
        print(f"\n{category}:")
        for app in apps:
            app_list.append((app_counter, app, category))
            tab_info = f" ({app.get('tab_count', 0)} tabs)" if 'tab_count' in app and app['tab_count'] > 0 else ""
            print(f"  {app_counter}. {app['name']} ({app['process_count']} processes{tab_info})")
            app_counter += 1
    
    # Demonstrate application details
    print("\nViewing details for Google Chrome:")
    _, chrome_app, chrome_category = app_list[0]
    print(f"Category: {chrome_category}")
    print(f"Total processes: {chrome_app['process_count']}")
    if 'tab_count' in chrome_app and chrome_app['tab_count'] > 0:
        print(f"Browser tabs: {chrome_app['tab_count']}")
    print("Processes:")
    for i, process in enumerate(chrome_app['processes'], 1):
        print(f"  {i}. PID: {process['pid']}, Name: {process['name']}")
    
    # Demonstrate closing an application
    print(f"\nClosing all processes for {chrome_app['name']}...")
    results = process_manager.close_application_processes(chrome_app['processes'])
    print(f"Closed {results['success']} processes.")
    print(f"{chrome_app['name']} has been closed. It is not uninstalled and can be reopened.")
    
    print("\nThank you for using Computer Cleaner!")
    return 0

if __name__ == "__main__":
    sys.exit(main())