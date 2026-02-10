from datetime import datetime

class Transaksi:
    def __init__(self, kasir):
        self.kasir = kasir
        self.items = []   # keranjang
        self.subtotal = 0
        self.diskon = 0
        self.total = 0

    def tambah_item(self, produk, jumlah):
        produk.kurangi_stok(jumlah)
        total = produk.harga_jual * jumlah

        self.items.append({
            "produk": produk,
            "jumlah": jumlah,
            "total": total
        })

        self.subtotal += total

    def hitung_total(self, diskon=0):
        self.diskon = diskon
        self.total = self.subtotal - diskon
