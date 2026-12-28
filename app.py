import streamlit as st
import urllib.parse

st.title("👕 Selamat Datang di CHENshop")
st.write("Pilih baju favoritmu, atur jumlahnya, dan pesan langsung via WhatsApp!")

nama = st.text_input("Nama Pembeli:")
ukuran = st.selectbox("Pilih Ukuran:", ["S", "M", "L", "XL"])

# Tambahan harga per baju jika ukuran besar
if ukuran == "L":
    tambahan = 5000
elif ukuran == "XL":
    tambahan = 10000
else:
    tambahan = 0

st.write("---")

# Daftar Produk: ("Nama Baju", Harga Dasar, "Link Foto")
# Kamu bebas menambah baris baru di sini untuk menambah jenis baju!
produk_list = [
    ("Kaos Polos Premium", 50000, "https://unsplash.com"),
    ("Kemeja Katun Casual", 85000, "https://unsplash.com"),
    ("Celana Panjang Santai", 95000, "https://unsplash.com"),
    ("Jaket Hoodie Harian", 120000, "https://unsplash.com")
]

total = 0
daftar_beli = ""

# Membuat tampilan berjejer 2 kolom per baris
kolom = st.columns(2)

for index, (nama_baju, harga_dasar, link_foto) in enumerate(produk_list):
    harga_akhir = harga_dasar + tambahan
    with kolom[index % 2]:
        st.image(link_foto, use_container_width=True)
        st.write(f"**{nama_baju}**")
        st.write(f"Rp {harga_akhir:,}".replace(",", "."))
        jml = st.number_input("Jumlah:", min_value=0, value=0, key=f"beli_{index}")
        
        if jml > 0:
            total += jml * harga_akhir
            daftar_beli += f"\n- {nama_baju}: {jml} pcs"

st.write("---")
st.subheader(f"Total Bayar: Rp {total:,}".replace(",", "."))

# Ganti angka di bawah ini dengan nomor WA Mama (awalan 62)
nomor_wa = "6281234567890"

if nama and total > 0:
    pesan = f"Halo CHENshop, saya *{nama}* (Ukuran {ukuran}) mau pesan:{daftar_beli}\n\n*Total: Rp {total:,}*".replace(",", ".")
    link_wa = f"https://wa.me{nomor_wa}?text={urllib.parse.quote(pesan)}"
    st.link_button("📲 Pesan Sekarang via WhatsApp", link_wa)
elif total == 0:
    st.info("Pilih minimal 1 baju di atas untuk mulai menghitung pesanan.")
else:
    st.warning("Isi Nama Pembeli dulu di atas untuk memunculkan tombol pesan WhatsApp ya!")
