import tkinter as tk
from tkinter import messagebox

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
        
        # Input frame
        input_frame = tk.Frame(root, bg='#ecf0f1', pady=10)
        input_frame.pack(fill=tk.X)
        
        self.task_entry = tk.Entry(input_frame, font=('Arial', 14), width=25)
        self.task_entry.pack(side=tk.LEFT, padx=10)
        self.task_entry.bind('<Return>', lambda e: self.add_task())
        
        add_btn = tk.Button(input_frame, text="Add Task", font=('Arial', 12),
                           bg='#2ecc71', fg='white', command=self.add_task)
        add_btn.pack(side=tk.LEFT, padx=5)
        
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
        
        # Button frame
        btn_frame = tk.Frame(root, bg='#ecf0f1', pady=10)
        btn_frame.pack(fill=tk.X)
        
        delete_btn = tk.Button(btn_frame, text="Delete Task", font=('Arial', 12),
                              bg='#e74c3c', fg='white', command=self.delete_task)
        delete_btn.pack(side=tk.LEFT, padx=10)
        
        clear_btn = tk.Button(btn_frame, text="Clear All", font=('Arial', 12),
                             bg='#95a5a6', fg='white', command=self.clear_all)
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Task counter
        self.counter_label = tk.Label(root, text="Tasks: 0", font=('Arial', 10),
                                     bg='#ecf0f1')
        self.counter_label.pack(fill=tk.X)
        
    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.task_list.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
            self.update_counter()
        else:
            messagebox.showwarning("Warning", "Please enter a task!")
    
    def delete_task(self):
        try:
            selected = self.task_list.curselection()[0]
            self.task_list.delete(selected)
            self.update_counter()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete!")
    
    def clear_all(self):
        if self.task_list.size() > 0:
            result = messagebox.askyesno("Confirm", "Delete all tasks?")
            if result:
                self.task_list.delete(0, tk.END)
                self.update_counter()
    
    def update_counter(self):
        count = self.task_list.size()
        self.counter_label.config(text=f"Tasks: {count}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
