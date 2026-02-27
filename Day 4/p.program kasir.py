import tkinter as tk

def hitung_total():
    try:
        # Mengambil input harga dan kuantitas
        harga = float(entry_harga.get())
        kuantitas = int(entry_kuantitas.get())
        
        # Menghitung total
        total = harga * kuantitas
        
        # Menampilkan hasil dengan format Rp
        label_total_hasil.config(text=f"Total: Rp.{total:,.2f}")
    except ValueError:
        label_total_hasil.config(text="Input harus angka!")

# Membuat window utama
window = tk.Tk()
window.title("Program Kasir")
window.geometry("300x250")

# Label dan Entry untuk Harga
label_harga = tk.Label(window, text="Harga:")
label_harga.pack(pady=(20, 0))
entry_harga = tk.Entry(window)
entry_harga.pack(pady=5)

# Label dan Entry untuk Kuantitas
label_kuantitas = tk.Label(window, text="Kuantitas:")
label_kuantitas.pack(pady=(10, 0))
entry_kuantitas = tk.Entry(window)
entry_kuantitas.pack(pady=5)

# Tombol Hitung Total
btn_hitung = tk.Button(window, text="Hitung Total", command=hitung_total)
btn_hitung.pack(pady=20)

# Label untuk menampilkan Total
label_total_hasil = tk.Label(window, text="Total: Rp.0.00")
label_total_hasil.pack()

# Menjalankan aplikasi
window.mainloop()