# 📝 Task Manager

A command-line task manager written in **Python**, with priorities and completion tracking.

I built it to practise programming fundamentals: functions, lists, dictionaries, conditionals, loops, input validation and code organisation. Later I rebuilt it with classes and file saving in [task-manager-oop](https://github.com/SamuelPCardoso/task-manager-oop).

> The terminal interface is in Brazilian Portuguese.

## ✨ Features

- Add a task with a title, description and priority
- List all tasks
- Mark a task as completed
- Edit a task (leave a field blank to keep its current value)
- Delete a task
- List pending tasks
- List completed tasks
- Three priority levels: High (A), Medium (M) and Low (B)

## 🧩 How a task is stored

Each task is a Python dictionary:

```python
{
    "title": "Study Python",
    "description": "Review functions and lists",
    "priority": "A",
    "completed": False
}
```

Tasks live in memory, so the list starts empty each time the program runs.

## ▶️ How to run

You only need Python 3. There are no external libraries.

```bash
git clone https://github.com/SamuelPCardoso/task-manager.git
cd task-manager
python task_manager.py
```

## 📚 What I practised

- Breaking a program into small functions
- Lists of dictionaries
- `while` loops and menus
- Validating user input (required title, valid priority, valid task number)
- Handling invalid numbers with `try`/`except`

## 👨‍💻 Author

**Samuel Cardoso**: [GitHub](https://github.com/SamuelPCardoso) · [LinkedIn](https://www.linkedin.com/in/samuel-cardoso-5a6a231b0/)
