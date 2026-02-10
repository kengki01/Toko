class produk:
    def __init__(self, kode, nama, kategori, satuan, harga_beli,
                harga_jual, stok, stok_minimum ):
        self.kode = kode 
        self.nama = nama
        self.kategori = kategori
        self.satuan = satuan
        self.harga_beli = harga_beli
        self.harga_jual = harga_jual
        self.stok = stok 
        self.stok_minimum = stok_minimum

    def kerugian_stok(self, jumlah):
        if jumlah > self.stok:
            raise ValueError("Stok Tidak Cukup !!")
        self.stok -= jumlah 

    def cek_stok_minimum(self):
        return self.stok <= self.stok_minimum 
    