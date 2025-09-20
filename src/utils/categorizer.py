class ApplicationCategorizer:
    def __init__(self):
        # Define application categories with keywords for identification
        self.categories = {
            "Browsers": {
                "keywords": ["chrome", "firefox", "safari", "edge", "opera", "brave", "chromium"],
                "description": "Web browsers and related processes"
            },
            "Communication Apps": {
                "keywords": ["slack", "discord", "teams", "skype", "zoom", "telegram", "whatsapp", 
                           "signal", "messenger", "thunderbird", "outlook"],
                "description": "Messaging, video calls, and communication tools"
            },
            "Media Players": {
                "keywords": ["spotify", "vlc", "mpv", "itunes", "winamp", "foobar2000", "media player",
                           "vlc.exe", "spotify.exe"],
                "description": "Audio and video playback applications"
            },
            "Office Apps": {
                "keywords": ["word", "excel", "powerpoint", "outlook", "thunderbird", "notepad++",
                           "libreoffice", "openoffice", "adobe reader", "acrobat"],
                "description": "Productivity and office suite applications"
            },
            "Development Tools": {
                "keywords": ["code", "pycharm", "idea", "eclipse", "sublime", "atom", "vim", "neovim",
                           "visual studio", "xcode", "android studio", "netbeans"],
                "description": "Programming IDEs and development tools"
            },
            "Utilities": {
                "keywords": ["taskmgr", "task manager", "activity monitor", "defender", "malwarebytes",
                           "antivirus", "cleaner", "optimizer", "scanner"],
                "description": "System utilities and maintenance tools"
            },
            "Graphics & Design": {
                "keywords": ["photoshop", "gimp", "illustrator", "coreldraw", "blender", "autocad",
                           "sketchup", "figma", "adobe"],
                "description": "Graphic design and creative applications"
            },
            "Games": {
                "keywords": ["steam", "epic", "origin", "uplay", "battle.net", "minecraft", "roblox",
                           "fortnite", "league of legends"],
                "description": "Gaming platforms and games"
            }
        }
    
    def categorize_application(self, app_name: str) -> str:
        """
        Categorize an application based on its name.
        Returns the category name or 'Other' if no match is found.
        """
        app_name_lower = app_name.lower()
        
        for category, info in self.categories.items():
            for keyword in info["keywords"]:
                if keyword in app_name_lower:
                    return category
        
        return "Other"
    
    def get_all_categories(self) -> dict:
        """
        Get all available categories with their descriptions.
        """
        return {name: info["description"] for name, info in self.categories.items()}
    
    def add_category(self, category_name: str, keywords: list, description: str = ""):
        """
        Add a new application category.
        """
        self.categories[category_name] = {
            "keywords": [kw.lower() for kw in keywords],
            "description": description
        }
    
    def remove_category(self, category_name: str):
        """
        Remove an application category.
        """
        if category_name in self.categories:
            del self.categories[category_name]

if __name__ == "__main__":
    categorizer = ApplicationCategorizer()
    
    # Test categorization
    test_apps = ["Google Chrome", "Mozilla Firefox", "Slack", "Spotify", "Visual Studio Code", "Unknown App"]
    
    for app in test_apps:
        category = categorizer.categorize_application(app)
        print(f"{app} -> {category}")