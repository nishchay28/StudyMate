import tkinter as tk
from tkinter import messagebox, ttk
import json
from datetime import datetime

DATA_FILE = "tasks.json"

# ------------------ Helper Functions ------------------ #
def load_tasks():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# ------------------ App Logic ------------------ #
def add_task():
    subject = subject_entry.get()
    topic = topic_entry.get()
    deadline = deadline_entry.get()
    difficulty = difficulty_var.get()

    if not subject or not topic or not deadline:
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    task = {
        "subject": subject,
        "topic": topic,
        "deadline": deadline,
        "difficulty": difficulty,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)
    update_tree()
    clear_entries()

def update_tree():
    for row in tree.get_children():
        tree.delete(row)
    for i, task in enumerate(tasks):
        tree.insert("", "end", values=(
            i+1,
            task["subject"],
            task["topic"],
            task["deadline"],
            task["difficulty"],
            "✅" if task["completed"] else "❌"
        ))

def mark_completed():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select Task", "Please select a task to mark complete.")
        return
    index = int(tree.item(selected[0], "values")[0]) - 1
    tasks[index]["completed"] = True
    save_tasks(tasks)
    update_tree()

def clear_entries():
    subject_entry.delete(0, tk.END)
    topic_entry.delete(0, tk.END)
    deadline_entry.delete(0, tk.END)
    difficulty_var.set(1)

# ------------------ UI Setup ------------------ #
root = tk.Tk()
root.title("StudyMate - Smart Study Planner")
root.geometry("780x500")
root.configure(bg="#EAF6F6")

# Title
title = tk.Label(
    root,
    text="📘 StudyMate - Smart Study Planner",
    font=("Segoe UI", 18, "bold"),
    fg="#114B5F",
    bg="#EAF6F6"
)
title.pack(pady=15)

# Form Frame
form_frame = tk.Frame(root, bg="#EAF6F6")
form_frame.pack(pady=5)

label_style = {"bg": "#EAF6F6", "fg": "#114B5F", "font": ("Segoe UI", 10, "bold")}

tk.Label(form_frame, text="Subject:", **label_style).grid(row=0, column=0, padx=5, pady=3, sticky="e")
subject_entry = tk.Entry(form_frame, width=20, font=("Segoe UI", 10))
subject_entry.grid(row=0, column=1, padx=5)

tk.Label(form_frame, text="Topic:", **label_style).grid(row=0, column=2, padx=5, pady=3, sticky="e")
topic_entry = tk.Entry(form_frame, width=20, font=("Segoe UI", 10))
topic_entry.grid(row=0, column=3, padx=5)

tk.Label(form_frame, text="Deadline (YYYY-MM-DD):", **label_style).grid(row=1, column=0, padx=5, pady=3, sticky="e")
deadline_entry = tk.Entry(form_frame, width=20, font=("Segoe UI", 10))
deadline_entry.grid(row=1, column=1, padx=5)

tk.Label(form_frame, text="Difficulty (1–5):", **label_style).grid(row=1, column=2, padx=5, pady=3, sticky="e")
difficulty_var = tk.IntVar(value=1)
tk.Spinbox(form_frame, from_=1, to=5, textvariable=difficulty_var, width=5, font=("Segoe UI", 10)).grid(row=1, column=3, padx=5)

# Buttons
button_style = {"font": ("Segoe UI", 10, "bold"), "bd": 0, "width": 15, "height": 1}

add_btn = tk.Button(root, text="➕ Add Task", command=add_task, bg="#3E8E7E", fg="white", **button_style)
add_btn.pack(pady=5)

mark_btn = tk.Button(root, text="✅ Mark Completed", command=mark_completed, bg="#5A189A", fg="white", **button_style)
mark_btn.pack(pady=5)

# Table (Treeview)
cols = ("#", "Subject", "Topic", "Deadline", "Difficulty", "Completed")
style = ttk.Style()
style.theme_use("clam")

style.configure("Treeview",
                background="#F8F9FA",
                foreground="#114B5F",
                rowheight=25,
                fieldbackground="#F8F9FA",
                font=("Segoe UI", 10))
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#3E8E7E", foreground="white")

tree = ttk.Treeview(root, columns=cols, show="headings", height=10)
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=110)
tree.pack(pady=10, padx=15, fill="both", expand=True)

# Load Data
tasks = load_tasks()
update_tree()

# Footer
footer = tk.Label(root, text="Made with 💡 by Nishchay", bg="#EAF6F6", fg="#5A189A", font=("Segoe UI", 9, "italic"))
footer.pack(pady=5)

root.mainloop()
