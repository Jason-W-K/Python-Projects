import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime

# Application settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

DATA_FILE = "tasks.json"


class ProductivityDashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Productivity Dashboard")
        self.geometry("950x650")
        self.minsize(750, 550)

        self.tasks = self.load_tasks()

        self.create_interface()
        self.refresh_tasks()
        self.update_clock()

    # Load saved tasks
    def load_tasks(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as file:
                    return json.load(file)
            except (json.JSONDecodeError, OSError):
                return []
        return []

    # Save tasks
    def save_tasks(self):
        with open(DATA_FILE, "w") as file:
            json.dump(self.tasks, file, indent=4)

    # Build interface
    def create_interface(self):

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=200)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="MY DASHBOARD",
            font=("Arial", 20, "bold")
        ).pack(pady=35)

        self.clock_label = ctk.CTkLabel(
            self.sidebar,
            text="",
            font=("Arial", 16)
        )
        self.clock_label.pack(pady=15)

        ctk.CTkLabel(
            self.sidebar,
            text="PRODUCTIVITY",
            font=("Arial", 12, "bold")
        ).pack(pady=(40, 10))

        self.total_label = ctk.CTkLabel(
            self.sidebar, text="Total tasks: 0"
        )
        self.total_label.pack(pady=8)

        self.completed_label = ctk.CTkLabel(
            self.sidebar, text="Completed: 0"
        )
        self.completed_label.pack(pady=8)

        self.pending_label = ctk.CTkLabel(
            self.sidebar, text="Pending: 0"
        )
        self.pending_label.pack(pady=8)

        # Main area
        self.main_area = ctk.CTkFrame(
            self, corner_radius=0
        )
        self.main_area.grid(
            row=0, column=1, sticky="nsew", padx=15, pady=15
        )

        self.main_area.grid_columnconfigure(0, weight=1)
        self.main_area.grid_rowconfigure(3, weight=1)

        ctk.CTkLabel(
            self.main_area,
            text="Personal Productivity",
            font=("Arial", 28, "bold")
        ).grid(row=0, column=0, sticky="w", padx=20, pady=20)

        # Task input
        input_frame = ctk.CTkFrame(self.main_area)
        input_frame.grid(
            row=1, column=0, sticky="ew", padx=20, pady=10
        )
        input_frame.grid_columnconfigure(0, weight=1)

        self.task_entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="Enter a new task..."
        )
        self.task_entry.grid(
            row=0, column=0, padx=10, pady=15, sticky="ew"
        )

        ctk.CTkButton(
            input_frame,
            text="Add Task",
            command=self.add_task
        ).grid(row=0, column=1, padx=10, pady=15)

        # Task list heading
        ctk.CTkLabel(
            self.main_area,
            text="MY TASKS",
            font=("Arial", 16, "bold")
        ).grid(row=2, column=0, sticky="w", padx=20, pady=10)

        # Scrollable task list
        self.task_frame = ctk.CTkScrollableFrame(
            self.main_area
        )
        self.task_frame.grid(
            row=3, column=0, sticky="nsew", padx=20, pady=10
        )

    # Add a new task
    def add_task(self):

        task_name = self.task_entry.get().strip()

        if not task_name:
            messagebox.showwarning(
                "Missing Task", "Please enter a task."
            )
            return

        self.tasks.append({
            "name": task_name,
            "completed": False,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M")
        })

        self.task_entry.delete(0, tk.END)

        self.save_tasks()
        self.refresh_tasks()

    # Mark task as completed
    def toggle_task(self, index, completed):

        self.tasks[index]["completed"] = completed

        self.save_tasks()
        self.refresh_tasks()

    # Delete task
    def delete_task(self, index):

        del self.tasks[index]

        self.save_tasks()
        self.refresh_tasks()

    # Display tasks
    def refresh_tasks(self):

        for widget in self.task_frame.winfo_children():
            widget.destroy()

        for index, task in enumerate(self.tasks):

            task_row = ctk.CTkFrame(self.task_frame)
            task_row.pack(fill="x", padx=5, pady=5)

            checkbox = ctk.CTkCheckBox(
                task_row,
                text=task["name"],
                command=lambda i=index, box=None: None
            )

            checkbox.configure(
                command=lambda i=index, box=checkbox:
                self.toggle_task(i, box.get())
            )

            checkbox.pack(
                side="left", padx=10, pady=12
            )

            if task["completed"]:
                checkbox.select()

            ctk.CTkButton(
                task_row,
                text="Delete",
                width=70,
                fg_color="#A83232",
                hover_color="#7D2020",
                command=lambda i=index: self.delete_task(i)
            ).pack(side="right", padx=10, pady=8)

        total = len(self.tasks)
        completed = sum(
            1 for task in self.tasks if task["completed"]
        )
        pending = total - completed

        self.total_label.configure(
            text=f"Total tasks: {total}"
        )
        self.completed_label.configure(
            text=f"Completed: {completed}"
        )
        self.pending_label.configure(
            text=f"Pending: {pending}"
        )

    # Update digital clock
    def update_clock(self):

        current_time = datetime.now().strftime(
            "%H:%M:%S\n%d %B %Y"
        )

        self.clock_label.configure(text=current_time)

        self.after(1000, self.update_clock)


if __name__ == "__main__":

    app = ProductivityDashboard()
    app.mainloop()