import tkinter as tk
from tkinter import messagebox
from src.gui.login_screen import LoginScreen
from src.gui.main_screen import MainScreen

class ComputerCleanerApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("800x600")
        self.root.configure(bg="white")
        
        # Try to import system components
        try:
            from src.system.scanner import SystemScanner
            from src.system.process_manager import ProcessManager
            self.scanner = SystemScanner()
            self.process_manager = ProcessManager()
            self.use_mock = False
        except ImportError:
            # Fallback to mock components if psutil is not available
            from src.system.mock_scanner import MockSystemScanner
            from src.system.process_manager import MockProcessManager
            self.scanner = MockSystemScanner()
            self.process_manager = MockProcessManager()
            self.use_mock = True
            print("Using mock components - psutil not available")
        
        from src.utils.categorizer import ApplicationCategorizer
        self.categorizer = ApplicationCategorizer()
        
        # Show login screen initially
        self.current_screen = None
        self.show_login_screen()
    
    def show_login_screen(self):
        # Clear any existing screen
        if self.current_screen:
            for widget in self.root.winfo_children():
                widget.destroy()
        
        # Create login screen
        self.current_screen = LoginScreen(self.root, self.show_main_screen)
        self.root.title("Computer Cleaner - Login")
    
    def show_main_screen(self):
        # Clear any existing screen
        if self.current_screen:
            for widget in self.root.winfo_children():
                widget.destroy()
        
        # Create main screen
        self.current_screen = MainScreen(self.root, self.show_login_screen)
        # Pass the scanner and process manager to the main screen
        self.current_screen.scanner = self.scanner
        self.current_screen.process_manager = self.process_manager
        self.current_screen.use_mock = self.use_mock
        self.root.title("Computer Cleaner")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = ComputerCleanerApp()
    app.run()