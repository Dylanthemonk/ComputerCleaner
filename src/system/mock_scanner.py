# Mock version of scanner for demonstration without psutil dependency

class MockSystemScanner:
    def __init__(self):
        # Define application categories
        self.categories = {
            "Browsers": ["chrome", "firefox", "safari", "edge", "opera", "brave"],
            "Communication Apps": ["slack", "discord", "teams", "skype", "zoom", "telegram", "whatsapp"],
            "Media Players": ["spotify", "vlc", "mpv", "itunes", "winamp", "foobar2000"],
            "Office Apps": ["word", "excel", "powerpoint", "outlook", "thunderbird", "notepad++"],
            "Development Tools": ["code", "pycharm", "idea", "eclipse", "sublime", "atom", "vim", "neovim"],
            "Utilities": ["taskmgr", "task manager", "activity monitor", "defender", "malwarebytes"]
        }
    
    def scan_running_processes(self):
        """
        Mock scan that returns sample data
        """
        return {
            "Browsers": [
                {
                    'name': 'Google Chrome',
                    'processes': [
                        {'pid': 1234, 'name': 'chrome.exe'},
                        {'pid': 1235, 'name': 'chrome.exe'},
                        {'pid': 1236, 'name': 'chrome.exe'}
                    ],
                    'process_count': 3,
                    'tab_count': 2,
                    'category': 'Browsers'
                },
                {
                    'name': 'Mozilla Firefox',
                    'processes': [
                        {'pid': 5678, 'name': 'firefox.exe'},
                        {'pid': 5679, 'name': 'firefox.exe'}
                    ],
                    'process_count': 2,
                    'tab_count': 1,
                    'category': 'Browsers'
                }
            ],
            "Communication Apps": [
                {
                    'name': 'Slack',
                    'processes': [
                        {'pid': 2345, 'name': 'slack.exe'}
                    ],
                    'process_count': 1,
                    'category': 'Communication Apps'
                },
                {
                    'name': 'Discord',
                    'processes': [
                        {'pid': 3456, 'name': 'discord.exe'},
                        {'pid': 3457, 'name': 'discord.exe'}
                    ],
                    'process_count': 2,
                    'category': 'Communication Apps'
                }
            ],
            "Media Players": [
                {
                    'name': 'Spotify',
                    'processes': [
                        {'pid': 4567, 'name': 'spotify.exe'}
                    ],
                    'process_count': 1,
                    'category': 'Media Players'
                }
            ]
        }
    
    def get_process_details(self, pid):
        """
        Mock process details
        """
        mock_processes = {
            1234: {
                'pid': 1234,
                'name': 'chrome.exe',
                'status': 'running',
                'cpu_percent': 5.2,
                'memory_percent': 1.8,
                'create_time': 1640995200,
                'num_threads': 25,
                'exe': '/usr/bin/google-chrome'
            },
            5678: {
                'pid': 5678,
                'name': 'firefox.exe',
                'status': 'running',
                'cpu_percent': 3.1,
                'memory_percent': 2.3,
                'create_time': 1640995500,
                'num_threads': 20,
                'exe': '/usr/bin/firefox'
            }
        }
        return mock_processes.get(pid)