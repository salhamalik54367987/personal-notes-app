import tkinter as tk
from tkinter import messagebox, filedialog
import datetime

# -------- Save Note --------
def save_note():
    note = text_area.get("1.0", tk.END).strip()
    if note:
        today = datetime.date.today().strftime("%Y-%m-%d")
        filename = f"Diary_{today}.txt"
        
        with open(filename, "a", encoding="utf-8") as file:
            file.write(f"\n--- {datetime.datetime.now().strftime('%H:%M:%S')} ---\n")
            file.write(note + "\n")
        
        messagebox.showinfo("Saved", f"Note saved in {filename}")
        text_area.delete("1.0", tk.END)
    else:
        messagebox.showwarning("Empty", "You cannot save an empty note.")

# -------- Open Diary --------
def open_diary():
    file_path = filedialog.askopenfilename(
        title="Open Diary File", 
        filetypes=[("Text Files", "*.txt")]
    )
    if file_path:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, content)

# -------- GUI --------
root = tk.Tk()
root.title("Personal Diary")
root.geometry("600x400")
root.config(bg="#f8e1f4")

title_label = tk.Label(root, text="📖 My Personal Diary", font=("Helvetica", 16, "bold"), bg="#f8e1f4", fg="#d63384")
title_label.pack(pady=10)

text_area = tk.Text(root, wrap="word", font=("Arial", 12), bg="#fff0f5", fg="#333", height=15, width=70)
text_area.pack(pady=10)

button_frame = tk.Frame(root, bg="#f8e1f4")
button_frame.pack(pady=10)

save_btn = tk.Button(button_frame, text="💾 Save Note", command=save_note, bg="#ff69b4", fg="white", font=("Arial", 10, "bold"))
save_btn.grid(row=0, column=0, padx=10)

open_btn = tk.Button(button_frame, text="📂 Open Diary", command=open_diary, bg="#ff1493", fg="white", font=("Arial", 10, "bold"))
open_btn.grid(row=0, column=1, padx=10)

exit_btn = tk.Button(button_frame, text="❌ Exit", command=root.quit, bg="#c71585", fg="white", font=("Arial", 10, "bold"))
exit_btn.grid(row=0, column=2, padx=10)

root.mainloop()
