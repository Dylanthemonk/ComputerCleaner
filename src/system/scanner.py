import psutil
import os
import platform
from typing import Dict, List, Any

class SystemScanner:
    def __init__(self):
        # Define application categories
        self.categories = {
            "Browsers": ["chrome", "firefox", "safari", "edge", "opera", "brave", "chromium"],
            "Communication Apps": ["slack", "discord", "teams", "skype", "zoom", "telegram", "whatsapp", "signal"],
            "Media Players": ["spotify", "vlc", "mpv", "itunes", "winamp", "foobar2000", "media player"],
            "Office Apps": ["word", "excel", "powerpoint", "outlook", "thunderbird", "notepad++", "libreoffice"],
            "Development Tools": ["code", "pycharm", "idea", "eclipse", "sublime", "atom", "vim", "neovim", "visual studio"],
            "Utilities": ["taskmgr", "task manager", "activity monitor", "defender", "malwarebytes"],
            "Graphics & Design": ["photoshop", "gimp", "illustrator", "coreldraw", "blender", "autocad", "sketchup", "figma", "adobe"],
            "Games": ["steam", "epic", "origin", "uplay", "battle.net", "minecraft", "roblox", "fortnite", "league of legends"]
        }
        
        # Common system process names to filter out
        self.system_processes = [
            "system", "registry", "services", "svchost", "lsass", "csrss", "smss", 
            "wininit", "winlogon", "dwm", "conhost", "taskhost", "dllhost",
            "system32", "syswow64", "driver", "kernel", "ntoskrnl", 
            "(sd-pam)", "systemd", "init-systemd", "systemd-journald", "systemd-logind", 
            "systemd-resolved", "systemd-timesyncd", "systemd-udevd", "rsyslogd", "cron",
            "dbus-daemon", "agetty", "login", "unattended-upgr"
        ]
    
    def scan_running_processes(self) -> Dict[str, List[Dict[str, Any]]]:
        """
        Scan all running processes and categorize them.
        Returns a dictionary with categories as keys and lists of applications as values.
        """
        categorized_processes = {category: [] for category in self.categories}
        categorized_processes["Other"] = []
        
        # Get all running processes
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'exe', 'cmdline']):
            try:
                processes.append({
                    'pid': proc.info['pid'],
                    'name': proc.info['name'],
                    'exe': proc.info['exe'] or '',
                    'cmdline': proc.info['cmdline'] or []
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                # Skip processes that can't be accessed
                continue
        
        # Categorize processes
        for process in processes:
            categorized = False
            process_name = process['name'].lower()
            
            # Filter out system processes
            if self._is_system_process(process):
                continue
            
            # Special handling for browsers to identify individual tabs
            if self._is_browser_process(process):
                browser_name = self._get_browser_name(process)
                # Check if browser already exists in category
                existing_app = None
                for app in categorized_processes["Browsers"]:
                    if app['name'] == browser_name:
                        existing_app = app
                        break
                
                if existing_app:
                    # Add process to existing browser
                    existing_app['processes'].append(process)
                    existing_app['process_count'] += 1
                    # Try to identify if this is a tab process
                    if self._is_browser_tab(process):
                        existing_app['tab_count'] = existing_app.get('tab_count', 0) + 1
                else:
                    # Create new browser entry
                    categorized_processes["Browsers"].append({
                        'name': browser_name,
                        'processes': [process],
                        'process_count': 1,
                        'tab_count': 1 if self._is_browser_tab(process) else 0,
                        'category': "Browsers"
                    })
                categorized = True
            else:
                # Check each category
                for category, keywords in self.categories.items():
                    for keyword in keywords:
                        if keyword in process_name:
                            # Check if application already exists in category
                            existing_app = None
                            for app in categorized_processes[category]:
                                if app['name'].lower() == process_name:
                                    existing_app = app
                                    break
                            
                            if existing_app:
                                # Add process to existing application
                                existing_app['processes'].append(process)
                                existing_app['process_count'] += 1
                            else:
                                # Create new application entry
                                categorized_processes[category].append({
                                    'name': process['name'],
                                    'processes': [process],
                                    'process_count': 1,
                                    'category': category
                                })
                            categorized = True
                            break
                    
                    if categorized:
                        break
            
            # If not categorized, add to "Other" category
            if not categorized:
                process_name = process['name']
                existing_app = None
                for app in categorized_processes["Other"]:
                    if app['name'] == process_name:
                        existing_app = app
                        break
                
                if existing_app:
                    existing_app['processes'].append(process)
                    existing_app['process_count'] += 1
                else:
                    categorized_processes["Other"].append({
                        'name': process['name'],
                        'processes': [process],
                        'process_count': 1,
                        'category': 'Other'
                    })
        
        # Remove empty categories
        categorized_processes = {k: v for k, v in categorized_processes.items() if v}
        
        return categorized_processes
    
    def _is_system_process(self, process: Dict[str, Any]) -> bool:
        """Check if a process is a system process that should be filtered out."""
        process_name = process['name'].lower()
        exe_path = process.get('exe', '').lower()
        
        # Check against system process names - be more selective
        system_indicators = [
            "system", "registry", "services", "svchost", "lsass", "csrss", "smss", 
            "wininit", "winlogon", "dwm", "conhost", "taskhost", "dllhost",
            "system32", "syswow64", "driver", "kernel", "ntoskrnl", 
            "(sd-pam)", "systemd", "init-systemd", "systemd-journald", "systemd-logind", 
            "systemd-resolved", "systemd-timesyncd", "systemd-udevd", "rsyslogd", "cron",
            "dbus-daemon", "agetty", "login", "unattended-upgr"
        ]
        
        for indicator in system_indicators:
            if indicator in process_name or indicator in exe_path:
                return True
        
        # Check if process is in system directories
        system_paths = [
            "c:\\windows\\system32", "c:\\windows\\syswow64", "c:\\windows",
            "/system", "/usr/lib", "/lib"
        ]
        
        for sys_path in system_paths:
            if sys_path in exe_path:
                return True
                
        return False
    
    def _is_browser_process(self, process: Dict[str, Any]) -> bool:
        """Check if a process is a browser process."""
        browser_indicators = ['chrome', 'firefox', 'safari', 'edge', 'opera', 'brave']
        process_name = process['name'].lower()
        return any(browser in process_name for browser in browser_indicators)
    
    def _get_browser_name(self, process: Dict[str, Any]) -> str:
        """Get the proper browser name from a browser process."""
        process_name = process['name'].lower()
        if 'chrome' in process_name:
            return 'Google Chrome'
        elif 'firefox' in process_name:
            return 'Mozilla Firefox'
        elif 'safari' in process_name:
            return 'Safari'
        elif 'edge' in process_name:
            return 'Microsoft Edge'
        elif 'opera' in process_name:
            return 'Opera'
        elif 'brave' in process_name:
            return 'Brave'
        else:
            return process['name']
    
    def _is_browser_tab(self, process: Dict[str, Any]) -> bool:
        """Check if a browser process represents a tab."""
        # This is a simplified check - in reality, this would be more complex
        # and depend on the specific browser
        cmdline = ' '.join(process.get('cmdline', [])).lower()
        process_name = process['name'].lower()
        
        # Chrome/Chromium tab processes often have these characteristics
        if 'chrome' in process_name:
            return '--type=renderer' in cmdline and '--extension-process' not in cmdline
        
        # Firefox tab processes
        if 'firefox' in process_name:
            return 'content' in cmdline or 'tab' in process_name
        
        return False
    
    def get_process_details(self, pid: int) -> Dict[str, Any]:
        """
        Get detailed information about a specific process.
        """
        try:
            process = psutil.Process(pid)
            return {
                'pid': process.pid,
                'name': process.name(),
                'status': process.status(),
                'cpu_percent': process.cpu_percent(),
                'memory_percent': process.memory_percent(),
                'create_time': process.create_time(),
                'num_threads': process.num_threads(),
                'exe': process.exe()
            }
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return None

if __name__ == "__main__":
    scanner = SystemScanner()
    results = scanner.scan_running_processes()
    
    for category, apps in results.items():
        print(f"\n{category}:")
        for app in apps:
            tab_info = f" ({app.get('tab_count', 0)} tabs)" if 'tab_count' in app else ""
            print(f"  - {app['name']} ({app['process_count']} processes{tab_info})")