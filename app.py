import streamlit as st
import urllib.parse

st.title("👕 Selamat Datang di CHENshop")
st.write("Pilih baju favoritmu di bawah ini dan pesan langsung via WhatsApp!")

menu_baju = {
    "Kaos Polos Premium": 50000,
    "Kemeja Katun Casual": 85000,
    "Celana Panjang Santai": 95000
}

pilihan = st.selectbox("Pilih Model Baju:", list(menu_baju.keys()))
harga_dasar = menu_baju[pilihan]

nama = st.text_input("Nama Pembeli:")
ukuran = st.selectbox("Pilih Ukuran:", ["S", "M", "L", "XL"])

if ukuran == "L":
    tambahan = 5000
elif ukuran == "XL":
    tambahan = 10000
else:
    tambahan = 0

harga_akhir = harga_dasar + tambahan
st.info(f"Harga Satuan (Ukuran {ukuran}): Rp {harga_akhir:,}".replace(",", "."))

jumlah = st.number_input("Jumlah Beli:", min_value=1, value=1)

total = harga_akhir * jumlah
st.subheader(f"Total Bayar: Rp {total:,}".replace(",", "."))

nomor_wa = "6281234567890"

if nama:
    pesan = f"Halo CHENshop, saya *{nama}* mau pesan:\n- Baju: {pilihan} (Ukuran {ukuran})\n- Jumlah: {jumlah} pcs\n- Total: Rp {total:,}".replace(",", ".")
    link_wa = f"https://wa.me/{nomor_wa}?text={urllib.parse.quote(pesan)}"
    st.link_button("📲 Pesan Sekarang via WhatsApp", link_wa)
else:
    st.warning("Isi Nama Pembeli dulu di atas untuk memunculkan tombol pesan WhatsApp ya!")

