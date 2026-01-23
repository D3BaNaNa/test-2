import tkinter as tk
from tkinter import messagebox
import os
import platform
import subprocess
import socket
import json

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Title
        title = tk.Label(root, text="My To-Do List", font=('Arial', 24, 'bold'),
                        bg='#3498db', fg='white', pady=10)
        title.pack(fill=tk.X)
        self.server_send("UI_show", "main.py_line9")
        
        # Input frame
        input_frame = tk.Frame(root, bg='#ecf0f1', pady=10)
        input_frame.pack(fill=tk.X)
        
        self.task_entry = tk.Entry(input_frame, font=('Arial', 14), width=25)
        self.task_entry.pack(side=tk.LEFT, padx=10)
        self.task_entry.bind('<Return>', lambda e: self.add_task())
        self.server_send("UI_show", "main.py_line18")
        
        add_btn = tk.Button(input_frame, text="Add Task", font=('Arial', 12),
                           bg='#2ecc71', fg='white', command=self.add_task)
        add_btn.pack(side=tk.LEFT, padx=5)
        self.server_send("UI_show", "main.py_line23")
        
        # Listbox frame
        list_frame = tk.Frame(root)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.task_list = tk.Listbox(list_frame, font=('Arial', 12),
                                    yscrollcommand=scrollbar.set,
                                    selectmode=tk.SINGLE, height=15)
        self.task_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_list.yview)
        self.server_send("UI_show", "main.py_line31")
        self.server_send("UI_show", "main.py_line37")
        
        # Button frame
        btn_frame = tk.Frame(root, bg='#ecf0f1', pady=10)
        btn_frame.pack(fill=tk.X)
        
        delete_btn = tk.Button(btn_frame, text="Delete Task", font=('Arial', 12),
                              bg='#e74c3c', fg='white', command=self.delete_task)
        delete_btn.pack(side=tk.LEFT, padx=10)
        self.server_send("UI_show", "main.py_line46")
        
        clear_btn = tk.Button(btn_frame, text="Clear All", font=('Arial', 12),
                             bg='#95a5a6', fg='white', command=self.clear_all)
        clear_btn.pack(side=tk.LEFT, padx=5)
        self.server_send("UI_show", "main.py_line51")
        
        # Task counter
        self.counter_label = tk.Label(root, text="Tasks: 0", font=('Arial', 10),
                                     bg='#ecf0f1')
        self.counter_label.pack(fill=tk.X)
        self.server_send("UI_show", "main.py_line57")
        
        # Aperture runner button
        self.aperture_btn = tk.Button(root, text="Run Aperture", font=('Arial', 12),
                                    bg='#9b59b6', fg='white', command=self.aperture_runner)
        self.aperture_btn.pack(pady=10)
        
    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.task_list.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
            self.update_counter()
        else:
            self.server_send("add_popup", "Please enter a task!")
    
    def delete_task(self):
        try:
            selected = self.task_list.curselection()[0]
            self.task_list.delete(selected)
            self.update_counter()
        except IndexError:
            self.server_send("add_popup", "Please select a task to delete!")
    
    def clear_all(self):
        if self.task_list.size() > 0:
            result = messagebox.askyesno("Confirm", "Delete all tasks?")
            if result:
                self.task_list.delete(0, tk.END)
                self.update_counter()
    
    def update_counter(self):
        count = self.task_list.size()
        self.counter_label.config(text=f"Tasks: {count}")
        
    def aperture_runner(self):
        system = platform.system()
        aperture_path = "./aperture"
        
        if system == "Windows":
            aperture_path += ".exe"
        elif system == "Darwin":  # macOS
            aperture_path += ".app"
        # Linux: no extension needed
        
        if os.path.exists(aperture_path):
            try:
                if system == "Windows":
                    subprocess.run([aperture_path], check=True)
                elif system == "Darwin":  # macOS
                    subprocess.run(["open", aperture_path], check=True)
                else:  # Linux
                    subprocess.run([aperture_path], check=True)
            except subprocess.CalledProcessError as e:
                self.server_send("add_popup", f"Failed to run aperture: {e}")
        else:
            self.server_send("add_popup", "Aperture file not found!")

    def server_send(self, content_type, content):
        data = {"type": content_type, "content": content}
        json_data = json.dumps(data)
        byte_data = json_data.encode('utf-8')
        length = len(byte_data)
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect(('localhost', 8080))
            sock.send(f"{length}\n".encode('utf-8'))
            sock.send(byte_data)
            sock.close()
        except Exception as e:
            print(f"Error sending data: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)