import tkinter as tk
from tkinter import messagebox


class TodoApp:
    DONE_MARK = "✔ "

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("To-Do Manager")
        self.root.geometry("600x800")
        self.root.config(bg="pink")
        
        self._build_title()
        self._build_input()
        self._build_list()
        self._build_buttons()
        
    # Ui
    def _build_title(self) -> None:
        tk.Label(
            self.root, text="My To-Do List", fg="black", bg="pink",
            font=("Arial", 22, "bold"),
        ).pack(pady=15)

    def _build_input(self) -> None:
        frame = tk.Frame(self.root, bg="pink")
        frame.pack(pady=10)

        self.task_entry = tk.Entry(frame, font=("Arial", 14), width=30)
        self.task_entry.pack(side=tk.LEFT, padx=5)
      
        tk.Button(frame, text="Add", width=8, command=self.add_task).pack(side=tk.LEFT)

    def _build_list(self) -> None:
        frame = tk.Frame(self.root)
        frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_list = tk.Listbox(
            frame, font=("Arial", 14), selectmode=tk.SINGLE,
            yscrollcommand=scrollbar.set, activestyle="none",
        )
        self.task_list.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_list.yview)

    def _build_buttons(self) -> None:
        frame = tk.Frame(self.root, bg="pink")
        frame.pack(pady=15)

        buttons = [
            ("Done / Undo",self.toggle_done),
            ("Delete", self.delete_task),
            ("Clear All", self.clear_all),
        ]
        for text, command in buttons:
            tk.Button(frame, text=text, width=12, command=command).pack(side=tk.LEFT, padx=5)

    # Action
    def add_task(self) -> None:
        task = self.task_entry.get().strip()
        if not task:
            messagebox.showwarning("Empty task", "Please write a task first.")
            return
        self.task_list.insert(tk.END, task)
        self.task_entry.delete(0, tk.END)

    def _selected_index(self):
        selection = self.task_list.curselection()
        if not selection:
            messagebox.showinfo("No selection", "Please select a task first.")
            return None
        return selection[0]

    def toggle_done(self) -> None:
        index = self._selected_index()
        if index is None:
            return

        text = self.task_list.get(index)
        if text.startswith(self.DONE_MARK):
            new_text, color = text[len(self.DONE_MARK):], "black"
        else:
            new_text, color = self.DONE_MARK + text, "gray"

        self.task_list.delete(index)
        self.task_list.insert(index, new_text)
        self.task_list.itemconfig(index, fg=color)

    def delete_task(self) -> None:
        index = self._selected_index()
        if index is not None:
            self.task_list.delete(index)

    def clear_all(self) -> None:
        if self.task_list.size() and messagebox.askyesno("Clear all", "Delete all tasks?"):
            self.task_list.delete(0, tk.END)


def main() -> None:
    root = tk.Tk()
    TodoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()