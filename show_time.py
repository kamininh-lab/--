import tkinter as tk
from datetime import datetime

def update_time():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    time_label.config(text=f"現在の時刻:\n{current_time}")
    root.after(1000, update_time)

root = tk.Tk()
root.title("時刻表示ツール")
root.geometry("300x150")

time_label = tk.Label(root, text="", font=("Helvetica", 14))
time_label.pack(expand=True)

update_time()

root.mainloop()
