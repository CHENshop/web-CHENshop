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

# Logika Aljabar & Pencabangan Tambahan Harga Ukuran
if ukuran == "L":
    tambahan = 5000
elif ukuran == "XL":
    tambahan = 10000
else:
    tambahan = 0

harga_akhir = harga_dasar + tambahan
st.info(f"Harga Satuan (Ukuran {ukuran}): Rp {harga_akhir:,}".replace(",", "."))

jumla…
