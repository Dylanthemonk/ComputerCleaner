#!/usr/bin/env python3
"""
User-friendly version of Computer Cleaner that focuses on user applications
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    print("Computer Cleaner - User Application Scanner")
    print("=" * 45)
    print("Finding user applications that can be cleaned...")
    
    # Try to import the real scanner
    try:
        from src.system.scanner import SystemScanner
        from src.utils.categorizer import ApplicationCategorizer
        
        scanner = SystemScanner()
        categorizer = ApplicationCategorizer()
        
        print("\nScanning for user applications...")
        process_data = scanner.scan_running_processes()
        
        # Filter out system processes and focus on user applications
        user_apps = {}
        user_categories = ["Browsers", "Communication Apps", "Media Players", "Office Apps", 
                          "Development Tools", "Graphics & Design", "Games"]
        
        for category, apps in process_data.items():
            if category in user_categories and apps:
                user_apps[category] = apps
        
        if not user_apps:
            print("\nNo user applications found running.")
            print("Most processes are system processes that shouldn't be closed.")
            print("\nThis is normal - it means your system is running efficiently")
            print("with no resource-heavy user applications currently active.")
            return 0
            
        print(f"\nFound {sum(len(apps) for apps in user_apps.values())} user applications:")
        print("-" * 40)
        
        app_list = []
        app_counter = 1
        
        for category, apps in user_apps.items():
            print(f"\n{category}:")
            for app in apps:
                app_list.append((app_counter, app, category))
                tab_info = f" ({app.get('tab_count', 0)} tabs)" if 'tab_count' in app and app['tab_count'] > 0 else ""
                print(f"  {app_counter}. {app['name']} ({app['process_count']} processes{tab_info})")
                app_counter += 1
        
        if app_list:
            print(f"\nTotal applications: {len(app_list)}")
            print("\nTo clean an application, you would:")
            print("1. Select it from the GUI interface")
            print("2. Choose to close individual processes or all processes")
            print("3. The application closes but remains installed and can be reopened")
            
            # Demonstrate with the first application if available
            if app_list:
                _, first_app, first_category = app_list[0]
                print(f"\nExample: Closing {first_app['name']}")
                print(f"- Category: {first_category}")
                print(f"- Processes to close: {first_app['process_count']}")
                print(f"- Result: {first_app['name']} will close but remain installed")
        
        return 0
        
    except ImportError as e:
        print(f"Error importing components: {e}")
        print("psutil may not be installed.")
        return 1
    except Exception as e:
        print(f"Error scanning processes: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())