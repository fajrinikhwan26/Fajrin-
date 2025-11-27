import tkinter as tk
from tkinter import messagebox

# DATA GLOBAL
nomor_urut = 1
daftar_tamu = []

# FUNGSI TAMBAH TAMU
def tambah_tamu():
    global nomor_urut

    nama = entry_nama.get().strip()
    pesan = entry_pesan.get().strip()

    if nama == "" or pesan == "":
        messagebox.showwarning("Peringatan", "Nama dan Pesan tidak boleh kosong!")
        return

    data = f"{nomor_urut}. {nama} - Pesan: {pesan}"
    daftar_tamu.append(data)

    listbox.insert(tk.END, data)

    nomor_urut += 1
    entry_nama.delete(0, tk.END)
    entry_pesan.delete(0, tk.END)

# FUNGSI RESET
def reset_daftar():
    global nomor_urut, daftar_tamu

    konfirmasi = messagebox.askyesno("Konfirmasi", "Yakin ingin mereset daftar?")
    if konfirmasi:
        listbox.delete(0, tk.END)
        daftar_tamu = []
        nomor_urut = 1
        messagebox.showinfo("Selesai", "Daftar tamu telah direset.")

# TAMPILAN
root = tk.Tk()
root.title("Buku Tamu Ulang Tahun Fajrin")

# Judul
tk.Label(root, text="Buku Tamu Ulang Tahun Fajrin", font=("Arial", 16)).pack(pady=5)

# Input Nama
tk.Label(root, text="Nama Tamu:").pack()
entry_nama = tk.Entry(root, width=35)
entry_nama.pack(pady=5)

# Input Pesan
tk.Label(root, text="Pesan:").pack()
entry_pesan = tk.Entry(root, width=35)
entry_pesan.pack(pady=5)

# Tombol Tambah
btn_tambah = tk.Button(root, text="Tambah Tamu", command=tambah_tamu)
btn_tambah.pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=50, height=12)
listbox.pack(pady=10)

# Tombol Reset
btn_reset = tk.Button(root, text="Reset Daftar", command=reset_daftar, bg="red", fg="white")
btn_reset.pack(pady=5)

root.mainloop()
