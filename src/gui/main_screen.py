import tkinter as tk
from tkinter import ttk, messagebox
import threading
from src.gui.process_view import ProcessView

class MainScreen:
    def __init__(self, root, on_logout):
        self.root = root
        self.on_logout = on_logout
        self.scanner = None
        self.process_manager = None
        self.use_mock = False
        self.process_data = {}
        self.category_frames = {}
        self.app_frames = {}
        self.setup_ui()
    
    def setup_ui(self):
        # Configure the main window
        self.root.title("Computer Cleaner")
        self.root.geometry("800x600")
        self.root.configure(bg="white")
        
        # Create header frame
        header_frame = tk.Frame(self.root, bg="white", padx=20, pady=10)
        header_frame.pack(fill=tk.X)
        
        # Logout button
        logout_button = tk.Button(
            header_frame,
            text="Logout",
            font=("Arial", 10),
            bg="#E0E0E0",
            fg="black",
            command=self.on_logout,
            relief="flat",
            padx=10
        )
        logout_button.pack(side=tk.RIGHT)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="Computer Cleaner",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="black"
        )
        title_label.pack(side=tk.LEFT)
        
        # Create main content frame
        content_frame = tk.Frame(self.root, bg="white", padx=20, pady=20)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scan & Clean button
        self.scan_button = tk.Button(
            content_frame,
            text="Scan & Clean",
            font=("Arial", 14, "bold"),
            bg="#4A90E2",
            fg="white",
            command=self.scan_and_clean,
            relief="flat",
            padx=20,
            pady=10
        )
        self.scan_button.pack(pady=20)
        
        # Progress bar (initially hidden)
        self.progress = ttk.Progressbar(
            content_frame,
            mode='indeterminate',
            length=300
        )
        
        # Results area
        results_frame = tk.Frame(content_frame, bg="white")
        results_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # Results label
        results_label = tk.Label(
            results_frame,
            text="Running Applications:",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="black"
        )
        results_label.pack(anchor="w")
        
        # Canvas for scrolling
        self.canvas = tk.Canvas(results_frame, bg="white", highlightthickness=0)
        scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            self._on_frame_configure
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bind mousewheel to canvas for scrolling
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", self._on_mousewheel)
        self.canvas.bind("<Button-5>", self._on_mousewheel)
        self.scrollable_frame.bind("<MouseWheel>", self._on_mousewheel)
        self.scrollable_frame.bind("<Button-4>", self._on_mousewheel)
        self.scrollable_frame.bind("<Button-5>", self._on_mousewheel)
    
    def scan_and_clean(self):
        # Disable the scan button during scanning
        print("Scan & Clean button clicked")  # Debug print
        self.scan_button.config(state="disabled", text="Scanning...")
        self.progress.pack(pady=10)
        self.progress.start()
        
        # Run scanning in a separate thread to prevent UI freezing
        scan_thread = threading.Thread(target=self.perform_scan)
        scan_thread.daemon = True
        scan_thread.start()
    
    def perform_scan(self):
        try:
            # Scan running processes
            if self.scanner:
                self.process_data = self.scanner.scan_running_processes()
            else:
                # Fallback to empty data if no scanner is available
                self.process_data = {}
            
            # Update UI in the main thread
            self.root.after(0, self.display_results)
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Scan failed: {str(e)}"))
            self.root.after(0, self.reset_scan_button)
    
    def display_results(self):
        # Clear previous results
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        self.category_frames = {}
        self.app_frames = {}
        
        # Define user-focused categories to display
        user_categories = [
            "Browsers", "Communication Apps", "Media Players", 
            "Office Apps", "Development Tools", "Graphics & Design", "Games"
        ]
        
        # Count user applications
        user_app_count = 0
        for category, apps in self.process_data.items():
            if category in user_categories:
                user_app_count += len(apps)
        
        # Display message if no user applications found
        if user_app_count == 0:
            no_apps_frame = tk.Frame(self.scrollable_frame, bg="white")
            no_apps_frame.pack(fill=tk.X, pady=20)
            
            no_apps_label = tk.Label(
                no_apps_frame,
                text="No user applications found running.\
\
Most processes are system processes that shouldn't be closed.\
This is normal - it means your system is running efficiently\
with no resource-heavy user applications currently active.",
                font=("Arial", 10),
                bg="white",
                fg="black",
                justify=tk.CENTER
            )
            no_apps_label.pack()
        else:
            # Display only user-focused categories and applications
            for category, apps in self.process_data.items():
                # Skip system categories or empty categories
                if category not in user_categories or not apps:
                    continue
                    
                # Category frame
                category_frame = tk.LabelFrame(
                    self.scrollable_frame,
                    text=category,
                    font=("Arial", 11, "bold"),
                    bg="white",
                    fg="black",
                    padx=10,
                    pady=10
                )
                category_frame.pack(fill=tk.X, pady=5)
                
                # Store reference to category frame
                self.category_frames[category] = category_frame
                
                # Applications in this category
                for app in apps:
                    app_frame = tk.Frame(category_frame, bg="white")
                    app_frame.pack(fill=tk.X, pady=2)
                    
                    # Store reference to app frame
                    if category not in self.app_frames:
                        self.app_frames[category] = {}
                    self.app_frames[category][app['name']] = app_frame
                    
                    # Application info with tab count for browsers
                    app_text = f"{app['name']} ({app['process_count']} processes)"
                    if 'tab_count' in app and app['tab_count'] > 0:
                        app_text += f" ({app['tab_count']} tabs)"
                    
                    app_label = tk.Label(
                        app_frame,
                        text=app_text,
                        font=("Arial", 10),
                        bg="white",
                        fg="black"
                    )
                    app_label.pack(side=tk.LEFT)
                    
                    # Close app button
                    close_btn = tk.Button(
                        app_frame,
                        text="Close All",
                        font=("Arial", 9),
                        bg="#FF6B6B",
                        fg="white",
                        command=lambda a=app: self.close_application(a),
                        relief="flat",
                        padx=10
                    )
                    close_btn.pack(side=tk.RIGHT)
                    
                    # View details button
                    details_btn = tk.Button(
                        app_frame,
                        text="View Details",
                        font=("Arial", 9),
                        bg="#4A90E2",
                        fg="white",
                        command=lambda a=app: self.view_details(a),
                        relief="flat",
                        padx=10
                    )
                    details_btn.pack(side=tk.RIGHT, padx=5)
        
        # Reset scan button
        self.reset_scan_button()
    
    def reset_scan_button(self):
        self.scan_button.config(state="normal", text="Scan & Clean")
        self.progress.stop()
        self.progress.pack_forget()
    
    def close_application(self, app):
        result = messagebox.askyesno(
            "Confirm Close",
            f"Are you sure you want to close all processes for {app['name']}?\n\nThis will shut down the application but not uninstall it."
        )
        
        if result:
            # If we have a process manager, use it
            if self.process_manager and not self.use_mock:
                results = self.process_manager.close_application_processes(app['processes'])
                
                if results['failed'] == 0:
                    messagebox.showinfo(
                        "Success",
                        f"All {results['success']} processes for {app['name']} closed successfully."
                    )
                    # Remove the application from the UI
                    self.remove_application_from_ui(app)
                else:
                    messagebox.showwarning(
                        "Partial Success",
                        f"Closed {results['success']} processes, but failed to close {results['failed']} processes."
                    )
            else:
                # Mock implementation
                messagebox.showinfo(
                    "Success",
                    f"All processes for {app['name']} would be closed.\n(Mock mode - no actual processes terminated)"
                )
                # Remove the application from the UI
                self.remove_application_from_ui(app)
    
    def remove_application_from_ui(self, app):
        # Find the app frame and remove it
        for category_name, apps in self.app_frames.items():
            if app['name'] in apps:
                app_frame = apps[app['name']]
                app_frame.destroy()
                del apps[app['name']]
                break
    
    def view_details(self, app):
        # Create and show the process view window
        # Pass a mock process manager if needed
        process_manager = self.process_manager if self.process_manager else None
        process_view = ProcessView(
            self.root, 
            app, 
            process_manager, 
            self.on_process_closed
        )
    
    def on_process_closed(self, app_data, close_all=False):
        # Update the UI when processes are closed
        if close_all:
            # Remove the entire application from UI
            self.remove_application_from_ui(app_data)
        else:
            # Update the process count
            category = app_data['category']
            app_name = app_data['name']
            
            if category in self.app_frames and app_name in self.app_frames[category]:
                app_frame = self.app_frames[category][app_name]
                # Update the label with new process count
                app_text = f"{app_name} ({app_data['process_count']} processes)"
                if 'tab_count' in app_data and app_data['tab_count'] > 0:
                    app_text += f" ({app_data['tab_count']} tabs)"
                
                for widget in app_frame.winfo_children():
                    if isinstance(widget, tk.Label):
                        widget.config(text=app_text)
                        break
    
    def _on_frame_configure(self, event):
        """Reset the scroll region to encompass the inner frame"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_mousewheel(self, event):
        """Handle mousewheel scrolling"""
        if event.num == 4 or event.delta > 0:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5 or event.delta < 0:
            self.canvas.yview_scroll(1, "units")

if __name__ == "__main__":
    root = tk.Tk()
    app = MainScreen(root, lambda: print("Logout clicked"))
    root.mainloop()