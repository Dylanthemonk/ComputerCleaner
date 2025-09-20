import tkinter as tk
from tkinter import ttk, messagebox

class LoginScreen:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.setup_ui()
    
    def setup_ui(self):
        # Configure the main window
        self.root.title("Computer Cleaner - Login")
        self.root.geometry("400x300")
        self.root.configure(bg="white")
        
        # Create a frame for the login form
        login_frame = tk.Frame(self.root, bg="white", padx=20, pady=20)
        login_frame.pack(expand=True)
        
        # Title
        title_label = tk.Label(
            login_frame, 
            text="Computer Cleaner", 
            font=("Arial", 20, "bold"), 
            bg="white", 
            fg="black"
        )
        title_label.pack(pady=(0, 20))
        
        # Username
        username_label = tk.Label(
            login_frame, 
            text="Username:", 
            font=("Arial", 12), 
            bg="white", 
            fg="black"
        )
        username_label.pack(anchor="w")
        
        self.username_entry = tk.Entry(
            login_frame, 
            font=("Arial", 12), 
            width=30,
            relief="solid",
            bd=1
        )
        self.username_entry.pack(pady=(5, 15), ipady=5)
        
        # Password
        password_label = tk.Label(
            login_frame, 
            text="Password:", 
            font=("Arial", 12), 
            bg="white", 
            fg="black"
        )
        password_label.pack(anchor="w")
        
        self.password_entry = tk.Entry(
            login_frame, 
            font=("Arial", 12), 
            width=30,
            show="*",
            relief="solid",
            bd=1
        )
        self.password_entry.pack(pady=(5, 15), ipady=5)
        
        # Login button
        login_button = tk.Button(
            login_frame, 
            text="Login", 
            font=("Arial", 12, "bold"), 
            bg="#4A90E2", 
            fg="white",
            command=self.handle_login,
            relief="flat",
            padx=20,
            pady=5
        )
        login_button.pack(pady=10)
        
        # Bind Enter key to login
        self.root.bind('<Return>', lambda event: self.handle_login())
        
        # Focus on username entry
        self.username_entry.focus()
    
    def handle_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        # Simple validation (in a real app, you would check against a database or authentication service)
        if username and password:
            # For demo purposes, any non-empty username/password works
            self.on_login_success()
        else:
            messagebox.showerror("Login Error", "Please enter both username and password")

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginScreen(root, lambda: print("Login successful"))
    root.mainloop()