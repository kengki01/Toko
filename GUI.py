import tkinter as tk
from tkinter import ttk, messagebox
from Produk import produk 
from Transaksi import Transaksi

class AplikasiKasir:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Kasir Toko")
        self.root.geometry("900x500")

        self.daftar_produk = []
        self.transaksi = Transaksi("Kasir A")

        self.buat_tampilan()

    def buat_tampilan(self):
        header = tk.Label(
            self.root, text="🏪 SISTEM KASIR TOKO",
            bg="#2c3e50", fg="white",
            font=("Segoe UI", 18, "bold")
        )
        header.pack(fill="x", pady=5)

        main = tk.Frame(self.root)
        main.pack(fill="both", expand=True)

        self.kiri = tk.Frame(main)
        self.kiri.pack(side="left", fill="y", padx=10)
        tk.Label(self.kiri, text="Jumlah Beli").pack(anchor="w")
        self.entry_jumlah = ttk.Entry(self.kiri)
        self.entry_jumlah.pack(fill="x")
        ttk.Button(
            self.kiri,
            text="🛒 Tambah ke Keranjang",
            command=self.tambah_ke_keranjang
        ).pack(pady=10)


        self.kanan = tk.Frame(main)
        self.kanan.pack(side="right", fill="both", expand=True)
        self.tabel_keranjang()
        self.panel_total()

        self.form_produk()
        self.tabel_produk()

    def form_produk(self):
        tk.Label(self.kiri, text="Tambah Produk",
                 font=("Segoe UI", 12, "bold")).pack()

        self.entri = {}
        fields = [
            "Kode", "Nama", "Kategori", "Satuan",
            "Harga Beli", "Harga Jual", "Stok", "Stok Minimum"
        ]

        for f in fields:
            tk.Label(self.kiri, text=f).pack(anchor="w")
            e = ttk.Entry(self.kiri)
            e.pack(fill="x")
            self.entri[f] = e

        ttk.Button(
            self.kiri, text="➕ Simpan Produk",
            command=self.tambah_produk
        ).pack(pady=10)

    def tambah_produk(self):
        try:
            p = produk(
                self.entri["Kode"].get(),
                self.entri["Nama"].get(),
                self.entri["Kategori"].get(),
                self.entri["Satuan"].get(),
                int(self.entri["Harga Beli"].get()),
                int(self.entri["Harga Jual"].get()),
                int(self.entri["Stok"].get()),
                int(self.entri["Stok Minimum"].get())
            )

            self.daftar_produk.append(p)
            self.update_tabel()
            messagebox.showinfo("Sukses", "Produk ditambahkan")

            for e in self.entri.values():
                e.delete(0, "end")

        except ValueError:
            messagebox.showerror("Error", "Input angka salah")

    def tabel_produk(self):
        self.tabel = ttk.Treeview(
            self.kanan,
            columns=("kode", "nama", "stok", "harga"),
            show="headings"
        )
        self.tabel.heading("kode", text="Kode")
        self.tabel.heading("nama", text="Nama")
        self.tabel.heading("stok", text="Stok")
        self.tabel.heading("harga", text="Harga")

        self.tabel.pack(fill="both", expand=True)

    def update_tabel(self):
        for i in self.tabel.get_children():
            self.tabel.delete(i)

        for p in self.daftar_produk:
            self.tabel.insert(
                "", "end",
                values=(p.kode, p.nama, p.stok, p.harga_jual)
            )

    def tabel_keranjang(self):
        tk.Label(
            self.kanan,
            text="Keranjang Belanja",
            font=("Segoe UI", 12, "bold")
        ).pack(pady=5)

        self.keranjang = ttk.Treeview(
            self.kanan,
            columns=("nama", "jumlah", "total"),
            show="headings",
            height=8
        )

        self.keranjang.heading("nama", text="Produk")
        self.keranjang.heading("jumlah", text="Jumlah")
        self.keranjang.heading("total", text="Total")

        self.keranjang.pack(fill="x", padx=5)

    def tambah_ke_keranjang(self):
        try:
            selected = self.tabel.focus()
            if not selected:
                messagebox.showwarning("Pilih Produk", "Pilih produk terlebih dahulu")
                return

            item = self.tabel.item(selected)["values"]
            kode = item[0]
            jumlah = int(self.entry_jumlah.get())

            produk = next(p for p in self.daftar_produk if p.kode == kode)

            self.transaksi.tambah_item(produk, jumlah)

            self.keranjang.insert(
                "",
                "end",
                values=(produk.nama, jumlah, produk.harga_jual * jumlah)
            )

            self.update_total()
            self.entry_jumlah.delete(0, "end")

        except ValueError:
            messagebox.showerror("Error", "Jumlah tidak valid")

    def panel_total(self):
        frame = tk.Frame(self.kanan)
        frame.pack(fill="x", pady=10)

        self.lbl_subtotal = tk.Label(frame, text="Subtotal: Rp 0")
        self.lbl_subtotal.pack(anchor="e")

        tk.Label(frame, text="Diskon").pack(anchor="w")
        self.entry_diskon = ttk.Entry(frame)
        self.entry_diskon.pack(fill="x")

        self.lbl_total = tk.Label(
            frame,
            text="Total: Rp 0",
            font=("Segoe UI", 12, "bold")
        )
        self.lbl_total.pack(anchor="e", pady=5)

    def update_total(self):
        diskon = int(self.entry_diskon.get()) if self.entry_diskon.get() else 0
        self.transaksi.hitung_total(diskon)

        self.lbl_subtotal.config(text=f"Subtotal: Rp {self.transaksi.subtotal}")
        self.lbl_total.config(text=f"Total: Rp {self.transaksi.total}")
