import tkinter as tk
from datetime import datetime, date

TASKS_FILE = "tasks.txt"

def load_tasks(filename=TASKS_FILE):
    tasks = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or "|" not in line:
                continue
            date_str, task_name = line.split("|", 1)
            try:
                event_date = datetime.strptime(date_str.strip(), "%Y-%m-%d").date()
                tasks.append((event_date, task_name.strip()))
            except ValueError:
                continue
    return tasks

root = tk.Tk()
root.title("Что мне делать, как мне жить?")
root.geometry("650x450")
root.configure(bg="#2a2c3b")

title_label = tk.Label(
    root, 
    text="Мои текущие задачи", 
    fg="#91adff", 
    bg="#2a2c3b", 
    font=("JetBrainsMono Nerd Font", 24, "bold", "underline")
)
title_label.pack(pady=20)

text_area = tk.Text(
    root, 
    bg="#2a2c3b", 
    fg="white", 
    font=("JetBrainsMono Nerd Font", 14, "bold"), 
    bd=0, 
    highlightthickness=0,
    cursor="arrow"
)
text_area.pack(fill="both", expand=True, padx=30, pady=10)

text_area.tag_config("past", foreground="#FF3333")
text_area.tag_config("present", foreground="#FF9900")
text_area.tag_config("future", foreground="#A0A0A0")

today = date.today()
tasks = load_tasks()

tasks.sort(key=lambda x: x[0])

for event_date, name in tasks:
    diff = (event_date - today).days
    
    if diff < 0:
        line_text = f"Прошло {abs(diff)} дней от {name}\n"
        text_area.insert("end", line_text, "past")
    elif diff == 0:
        line_text = f"Прямо щаз происходит {name}\n"
        text_area.insert("end", line_text, "present")
    else:
        line_text = f"Осталось {diff} дней до {name}\n"
        text_area.insert("end", line_text, "future")

text_area.config(state="disabled")

root.mainloop()