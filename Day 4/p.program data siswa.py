import tkinter as tk
from tkinter import messagebox

def simpan_data():
    data = f"""
    Nama: {entry_nama.get()}
    Tanggal Lahir: {entry_tgl.get()}
    Asal Sekolah: {entry_sekolah.get()}
    NISN: {entry_nisn.get()}
    Nama Ayah: {entry_ayah.get()}
    Nama Ibu: {entry_ibu.get()}
    No HP: {entry_hp.get()}
    Alamat: {text_alamat.get("1.0", tk.END)}
    """
    messagebox.showinfo("Data Tersimpan", data)

root = tk.Tk()
root.title("Data Siswa Baru")
root.geometry("400x500")

tk.Label(root, text="Nama Lengkap").pack()
entry_nama = tk.Entry(root)
entry_nama.pack()

tk.Label(root, text="Tanggal Lahir").pack()
entry_tgl = tk.Entry(root)
entry_tgl.pack()

tk.Label(root, text="Asal Sekolah").pack()
entry_sekolah = tk.Entry(root)
entry_sekolah.pack()

tk.Label(root, text="NISN").pack()
entry_nisn = tk.Entry(root)
entry_nisn.pack()

tk.Label(root, text="Nama Ayah").pack()
entry_ayah = tk.Entry(root)
entry_ayah.pack()

tk.Label(root, text="Nama Ibu").pack()
entry_ibu = tk.Entry(root)
entry_ibu.pack()

tk.Label(root, text="No HP").pack()
entry_hp = tk.Entry(root)
entry_hp.pack()

tk.Label(root, text="Alamat").pack()
text_alamat = tk.Text(root, height=4)
text_alamat.pack()

tk.Button(root, text="Simpan", command=simpan_data).pack(pady=10)

root.mainloop()