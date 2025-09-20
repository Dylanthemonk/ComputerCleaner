#!/usr/bin/env python3
"""
Enhanced test script to see what processes are actually running on the system
with improved categorization
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    print("Computer Cleaner - Enhanced Process Scanner")
    print("=" * 45)
    
    # Try to import the real scanner
    try:
        from src.system.scanner import SystemScanner
        from src.utils.categorizer import ApplicationCategorizer
        
        scanner = SystemScanner()
        categorizer = ApplicationCategorizer()
        
        # Add some Linux-specific categories
        categorizer.add_category("Development Tools", ["node", "python", "bash", "sh", "vim", "nano"], "Development and scripting tools")
        categorizer.add_category("System Tools", ["systemd", "init", "cron", "rsyslogd", "dbus", "agetty"], "System and background processes")
        categorizer.add_category("Utilities", ["sleep"], "Utility processes")
        
        print("Using real system scanner with enhanced categorization...")
        
        # Get all processes
        processes = []
        try:
            import psutil
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    processes.append({
                        'pid': proc.info['pid'],
                        'name': proc.info['name']
                    })
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    continue
        except ImportError:
            print("psutil not available, cannot scan processes")
            return 1
        
        if not processes:
            print("No processes found or access denied.")
            return 1
            
        print(f"\nFound {len(processes)} total processes")
        
        # Categorize processes
        categorized = {}
        for process in processes:
            category = categorizer.categorize_application(process['name'])
            if category not in categorized:
                categorized[category] = []
            categorized[category].append(process)
        
        # Display categorized processes
        print("\nCategorized Applications:")
        print("-" * 25)
        
        total_categorized = 0
        for category in sorted(categorized.keys()):
            apps = categorized[category]
            if apps:  # Only show categories with apps
                print(f"\n{category}:")
                # Group by application name
                app_groups = {}
                for app in apps:
                    name = app['name']
                    if name not in app_groups:
                        app_groups[name] = []
                    app_groups[name].append(app)
                
                for app_name, app_instances in app_groups.items():
                    print(f"  {app_name} ({len(app_instances)} processes)")
                    total_categorized += len(app_instances)
        
        uncategorized_count = len(processes) - total_categorized
        print(f"\nTotal categorized: {total_categorized}")
        print(f"Uncategorized processes: {uncategorized_count}")
        
        # Show some examples of what can be cleaned
        print("\nApplications you might want to clean:")
        print("-" * 35)
        
        interesting_categories = ["Browsers", "Communication Apps", "Media Players", "Development Tools"]
        found_interesting = False
        for category in interesting_categories:
            if category in categorized and categorized[category]:
                print(f"\n{category}:")
                app_groups = {}
                for app in categorized[category]:
                    name = app['name']
                    if name not in app_groups:
                        app_groups[name] = []
                    app_groups[name].append(app)
                
                for app_name, app_instances in app_groups.items():
                    print(f"  {app_name} ({len(app_instances)} processes)")
                found_interesting = True
        
        if not found_interesting:
            print("No user applications found running.")
            print("Most processes are system processes that shouldn't be closed.")
        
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