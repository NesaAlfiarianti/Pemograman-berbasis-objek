
# Program: Contoh Polymorphism (Keluarga impian eca)
# Oleh: Nesa Alfiarianti (eca)

# Kelas induk
class Manusia:
    def __init__(self, nama):
        self.nama = nama

    def aktivitas(self):
        print(f"{self.nama} melakukan aktivitas umum.")

# Kelas turunan 1
class Ayah(Manusia):
    def aktivitas(self):
        print(f"{self.nama} sedang duduk di meja makan sambil minum kopi.")

# Kelas turunan 2
class Ibu(Manusia):
    def aktivitas(self):
        print(f"{self.nama} sedang menyiapkan sarapan di dapur.")

# Kelas turunan 3
class Anak(Manusia):
    def aktivitas(self):
        print(f"{self.nama} sedang membantu ibu menyiapkan sarapan.")

# Fungsi polymorphism: memanggil aktivitas sesuai objek
def tampilkan_aktivitas(manusia):
    manusia.aktivitas()

# Membuat objek manusia
ayah = Ayah("Ayah")
ibu = Ibu("Ibu")
eca = Anak("Eca")

# Menyimpan semua objek dalam list
keluarga = [ayah, ibu, eca]

# Menampilkan aktivitas masing-masing (polymorphism)
for anggota in keluarga:
    tampilkan_aktivitas(anggota)
