import tkinter as tk
from datetime import datetime

def show_time():
    # 現在の時刻を取得してフォーマット
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # ラベルのテキストを更新
    time_label.config(text=f"現在の時刻:\n{current_time}")

# メインウィンドウの作成
root = tk.Tk()
root.title("時刻表示ツール")
root.geometry("300x150")

# 時刻を表示するためのラベル
time_label = tk.Label(root, text="ボタンをクリックしてください", font=("Helvetica", 14))
time_label.pack(expand=True)

# クリック用のボタン
button = tk.Button(root, text="時刻を表示", command=show_time, font=("Helvetica", 12))
button.pack(pady=10)

# アプリケーションの実行
root.mainloop()
