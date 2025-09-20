import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from system.scanner import SystemScanner
    scanner = SystemScanner()
    results = scanner.scan_running_processes()
    
    print("Scanner Results:")
    print("=" * 50)
    for category, apps in results.items():
        print(f"\n{category}:")
        for app in apps:
            tab_info = f" ({app.get('tab_count', 0)} tabs)" if 'tab_count' in app else ""
            print(f"  - {app['name']} ({app['process_count']} processes{tab_info})")
            print(f"    Processes: {[p['name'] for p in app['processes']]}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()