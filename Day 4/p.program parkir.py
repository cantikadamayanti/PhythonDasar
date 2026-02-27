import tkinter as tk
from tkinter import messagebox

BIAYA_PER_JAM = 2000

def hitung_biaya():
    try:
        masuk = int(entry_masuk.get())
        keluar = int(entry_keluar.get())
        lama = keluar - masuk
        
        if lama <= 0:
            messagebox.showerror("Error", "Jam keluar harus lebih besar!")
            return
        
        total = lama * BIAYA_PER_JAM
        label_biaya.config(text=f"Biaya: Rp {total:,}")
    except:
        messagebox.showerror("Error", "Masukkan jam dengan benar!")

root = tk.Tk()
root.title("Program Parkir")
root.geometry("350x250")

tk.Label(root, text="Jam Masuk").pack()
entry_masuk = tk.Entry(root)
entry_masuk.pack()

tk.Label(root, text="Jam Keluar").pack()
entry_keluar = tk.Entry(root)
entry_keluar.pack()

tk.Button(root, text="Hitung Biaya", command=hitung_biaya).pack(pady=10)

label_biaya = tk.Label(root, text="Biaya: Rp 0")
label_biaya.pack()

root.mainloop()