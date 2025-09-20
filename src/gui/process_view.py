import tkinter as tk
from tkinter import ttk, messagebox
import psutil

class ProcessView:
    def __init__(self, parent, app_data, process_manager, on_close_callback):
        self.parent = parent
        self.app_data = app_data
        self.process_manager = process_manager
        self.on_close_callback = on_close_callback
        self.setup_ui()
    
    def setup_ui(self):
        # Create a new top-level window
        self.window = tk.Toplevel(self.parent)
        self.window.title(f"Process Details - {self.app_data['name']}")
        self.window.geometry("600x400")
        self.window.configure(bg="white")
        
        # Create main frame
        main_frame = tk.Frame(self.window, bg="white", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Application header
        header_frame = tk.Frame(main_frame, bg="white")
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        app_label = tk.Label(
            header_frame,
            text=self.app_data['name'],
            font=("Arial", 16, "bold"),
            bg="white",
            fg="black"
        )
        app_label.pack(side=tk.LEFT)
        
        close_all_btn = tk.Button(
            header_frame,
            text="Close All Processes",
            font=("Arial", 10),
            bg="#FF6B6B",
            fg="white",
            command=self.close_all_processes,
            relief="flat",
            padx=10
        )
        close_all_btn.pack(side=tk.RIGHT)
        
        # Process count
        count_text = f"{self.app_data['process_count']} processes"
        if 'tab_count' in self.app_data and self.app_data['tab_count'] > 0:
            count_text += f" ({self.app_data['tab_count']} tabs)"
            
        count_label = tk.Label(
            header_frame,
            text=count_text,
            font=("Arial", 10),
            bg="white",
            fg="gray"
        )
        count_label.pack(side=tk.RIGHT, padx=10)
        
        # Create treeview for processes
        columns = ("PID", "Name", "Status", "CPU %", "Memory %")
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=15)
        
        # Define headings
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        
        # Insert processes
        for process in self.app_data['processes']:
            # In mock mode or when psutil is not available, use mock data
            if 'cpu_percent' in process:
                # Real data
                self.tree.insert("", "end", values=(
                    process['pid'],
                    process['name'],
                    process.get('status', 'N/A'),
                    process.get('cpu_percent', 'N/A'),
                    process.get('memory_percent', 'N/A')
                ))
            else:
                # Mock data
                self.tree.insert("", "end", values=(
                    process['pid'],
                    process['name'],
                    "Running",
                    "N/A",
                    "N/A"
                ))
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack treeview and scrollbar
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Close selected button
        button_frame = tk.Frame(main_frame, bg="white")
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        close_selected_btn = tk.Button(
            button_frame,
            text="Close Selected Process",
            font=("Arial", 10),
            bg="#FF6B6B",
            fg="white",
            command=self.close_selected_process,
            relief="flat",
            padx=10
        )
        close_selected_btn.pack(side=tk.RIGHT)
        
        refresh_btn = tk.Button(
            button_frame,
            text="Refresh",
            font=("Arial", 10),
            bg="#4A90E2",
            fg="white",
            command=self.refresh_view,
            relief="flat",
            padx=10
        )
        refresh_btn.pack(side=tk.RIGHT, padx=5)
    
    def close_selected_process(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("No Selection", "Please select a process to close.")
            return
        
        # Get the PID from the selected item
        item = self.tree.item(selected_item)
        pid = int(item['values'][0])
        
        # Find the process in our data
        process_to_close = None
        for process in self.app_data['processes']:
            if process['pid'] == pid:
                process_to_close = process
                break
        
        if process_to_close:
            # Close the process
            success = False
            if self.process_manager:
                success = self.process_manager.close_process(pid)
            else:
                # Mock implementation
                success = True  # Always succeed in mock mode
            
            if success:
                messagebox.showinfo("Success", f"Process {pid} closed successfully.")
                # Remove from treeview
                self.tree.delete(selected_item)
                # Update app data
                self.app_data['processes'] = [p for p in self.app_data['processes'] if p['pid'] != pid]
                self.app_data['process_count'] -= 1
                # Update tab count if applicable
                if 'tab_count' in self.app_data and self.app_data['tab_count'] > 0:
                    self.app_data['tab_count'] -= 1
                # Call the callback to update the main screen
                if self.on_close_callback:
                    self.on_close_callback(self.app_data)
            else:
                messagebox.showerror("Error", f"Failed to close process {pid}.")
        else:
            messagebox.showerror("Error", "Selected process not found.")
    
    def close_all_processes(self):
        result = messagebox.askyesno(
            "Confirm Close All",
            f"Are you sure you want to close all {self.app_data['process_count']} processes for {self.app_data['name']}?"
        )
        
        if result:
            if self.process_manager:
                results = self.process_manager.close_application_processes(self.app_data['processes'])
            else:
                # Mock implementation
                results = {'success': self.app_data['process_count'], 'failed': 0}
            
            if results['failed'] == 0:
                messagebox.showinfo(
                    "Success",
                    f"All {results['success']} processes for {self.app_data['name']} closed successfully."
                )
                # Close the window
                self.window.destroy()
                # Call the callback to update the main screen
                if self.on_close_callback:
                    self.on_close_callback(self.app_data, close_all=True)
            else:
                messagebox.showwarning(
                    "Partial Success",
                    f"Closed {results['success']} processes, but failed to close {results['failed']} processes."
                )
    
    def refresh_view(self):
        # Clear the treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Refresh process data
        updated_processes = []
        for process in self.app_data['processes']:
            # In mock mode, just add all processes back
            updated_processes.append(process)
            
            if 'cpu_percent' in process:
                # Real data
                self.tree.insert("", "end", values=(
                    process['pid'],
                    process['name'],
                    process.get('status', 'N/A'),
                    process.get('cpu_percent', 'N/A'),
                    process.get('memory_percent', 'N/A')
                ))
            else:
                # Mock data
                self.tree.insert("", "end", values=(
                    process['pid'],
                    process['name'],
                    "Running",
                    "N/A",
                    "N/A"
                ))
        
        # Update app data
        self.app_data['processes'] = updated_processes
        self.app_data['process_count'] = len(updated_processes)
        
        # Update the header
        for widget in self.window.winfo_children()[0].winfo_children()[0].winfo_children():
            if isinstance(widget, tk.Label) and "processes" in widget.cget("text"):
                count_text = f"{self.app_data['process_count']} processes"
                if 'tab_count' in self.app_data and self.app_data['tab_count'] > 0:
                    count_text += f" ({self.app_data['tab_count']} tabs)"
                widget.config(text=count_text)

if __name__ == "__main__":
    # This is just for testing the UI component
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    
    # Mock data for testing
    mock_app_data = {
        'name': 'Google Chrome',
        'process_count': 5,
        'processes': [
            {'pid': 1234, 'name': 'chrome.exe'},
            {'pid': 1235, 'name': 'chrome.exe'},
            {'pid': 1236, 'name': 'chrome.exe'},
            {'pid': 1237, 'name': 'chrome.exe'},
            {'pid': 1238, 'name': 'chrome.exe'}
        ]
    }
    
    # Mock process manager
    class MockProcessManager:
        def close_process(self, pid):
            return True
        
        def close_application_processes(self, processes):
            return {'success': len(processes), 'failed': 0}
    
    process_view = ProcessView(root, mock_app_data, MockProcessManager(), None)
    root.mainloop()