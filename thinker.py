import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
import os

# File to save tasks
TASKS_FILE = "tasks.txt"

# Function to add a task
def add_task():
    task_text = entry.get().strip()
    if task_text:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        full_task = f"{task_text} [Added: {timestamp}]"
        listbox.insert(tk.END, full_task)
        entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Input Error", "Please enter a task.")

# Function to delete a task
def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        save_tasks()
    except IndexError:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")

# Function to mark task as complete
def mark_complete():
    try:
        selected = listbox.curselection()[0]
        task = listbox.get(selected)
        if "[Done]" not in task:
            listbox.delete(selected)
            task = "[Done] " + task
            listbox.insert(selected, task)
            save_tasks()
    except IndexError:
        messagebox.showwarning("Selection Error", "Please select a task to mark as done.")

# Save all tasks to file
def save_tasks():
    with open(TASKS_FILE, "w") as file:
        for i in range(listbox.size()):
            file.write(listbox.get(i) + "\n")

# Load tasks from file (if exists)
def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as file:
            for line in file:
                listbox.insert(tk.END, line.strip())

# ----------------- GUI Setup -----------------

root = tk.Tk()
root.title("Enhanced To-Do List")
root.geometry("500x450")
root.resizable(False, False)

# Title label
title = tk.Label(root, text="📝 My To-Do List", font=("Helvetica", 16, "bold"))
title.pack(pady=10)

# Entry frame
entry_frame = tk.Frame(root)
entry_frame.pack(pady=5)

entry = tk.Entry(entry_frame, width=40, font=("Helvetica", 12))
entry.grid(row=0, column=0, padx=5)

add_btn = tk.Button(entry_frame, text="Add Task", command=add_task, bg="#4CAF50", fg="white", width=12)
add_btn.grid(row=0, column=1)

# Listbox with scrollbar
list_frame = tk.Frame(root)
list_frame.pack(pady=10)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(list_frame, width=65, height=12, yscrollcommand=scrollbar.set, font=("Courier", 10))
listbox.pack()

scrollbar.config(command=listbox.yview)

# Action buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

delete_btn = tk.Button(button_frame, text="Remove Task", command=delete_task, width=20, bg="#f44336", fg="white")
delete_btn.grid(row=0, column=0, padx=5)

done_btn = tk.Button(button_frame, text="Mark as Complete", command=mark_complete, width=20, bg="#2196F3", fg="white")
done_btn.grid(row=0, column=1, padx=5)

# Load existing tasks
load_tasks()

# Run the app
root.mainloop()

