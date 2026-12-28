import streamlit as st
import urllib.parse

st.title("👕 Selamat Datang di CHENshop")
st.write("Pilih baju favoritmu, atur warna & ukuran, lalu masukkan ke keranjang!")
st.info("🔥 **PROMO SPESIAL:** Beli minimal **5 pcs baju** (boleh campur model/ukuran), langsung dapat **potongan Rp 10.000 per baju**!")

if "produk" not in st.session_state:
    st.session_state.produk = [
        {"nama": "Kaos Polos Premium", "harga": 50000, "stok": 5, "foto": "https://unsplash.com"},
        {"nama": "Kemeja Katun Casual", "harga": 85000, "stok": 5, "foto": "https://unsplash.com"},
        {"nama": "Celana Panjang Santai", "harga": 95000, "stok": 5, "foto": "https://unsplash.com"},
        {"nama": "Jaket Hoodie Harian", "harga": 120000, "stok": 5, "foto": "https://unsplash.com"}
    ]

if "keranjang" not in st.session_state:
    st.session_state.keranjang = []

kolom = st.columns(2)
for index, item in enumerate(st.session_state.produk):
    with kolom[index % 2]:
        st.image(item["foto"], use_container_width=True)
        st.write(f"**{item['nama']}**")
        st.write(f"Mulai Rp {item['harga']:,}".replace(",", "."))
        
        if item["stok"] > 0:
            st.caption(f"📦 Sisa Stok: **{item['stok']} pcs**")
            warna = st.selectbox("Warna:", ["Hitam", "Putih", "Navy", "Abu-abu", "Sesuai Foto"], key=f"wrn_{index}")
            ukuran = st.selectbox("Ukuran:", ["S", "M", "L", "XL"], key=f"uk_{index}")
            jumlah = st.number_input("Jumlah:", min_value=1, max_value=item["stok"], value=1, key=f"jml_{index}")
            
            if st.button("➕ Tambah ke Keranjang", key=f"btn_{index}"):
                tambahan = 5000 if ukuran == "L" else (10000 if ukuran == "XL" else 0)
                harga_satuan = item["harga"] + tambahan
                subtotal = harga_satuan * jumlah
                
                st.session_state.produk[index]["stok"] -= jumlah
                
                st.session_state.keranjang.append({
                    "index_produk": index,
                    "nama": item["nama"],
                    "warna": warna,
                    "ukuran": ukuran,
                    "jumlah": jumlah,
                    "subtotal": subtotal
                })
                st.rerun()
        else:
            st.error("❌ Stok Habis!")

st.write("---")
st.subheader("🛒 Keranjang Belanja & Pengiriman")

if len(st.session_state.keranjang) == 0:
    st.info("Keranjang masih kosong. Silakan pilih baju di atas!")
else:
    subtotal_semua = 0
    total_pcs = 0
    rincian_wa = ""
    
    for i, beli in enumerate(st.session_state.keranjang):
        harga_teks = f"Rp {beli['subtotal']:,}".replace(",", ".")
        st.write(f"{i+1}. **{beli['nama']}** ({beli['warna']}, Ukuran {beli['ukuran']}) — {beli['jumlah']} pcs = **{harga_teks}**")
        subtotal_semua += beli["subtotal"]
        total_pcs += beli["jumlah"]
        rincian_wa += f"\n- {beli['nama']} ({beli['warna']}, {beli['ukuran']}): {beli['jumlah']} pcs = {harga_teks}"
    
    if total_pcs >= 5:
        diskon = total_pcs * 10000
        st.success(f"🎉 Promo Aktif ({total_pcs} pcs)! Potongan Rp 10.000/pcs = -Rp {diskon:,}".replace(",", "."))
    else:
        diskon = 0
        kurang_pcs = 5 - total_pcs
        st.caption(f"💡 Tambah **{kurang_pcs} pcs** baju lagi untuk dapat potongan Rp 10.000 per baju!")

    total_akhir = subtotal_semua - diskon
    st.subheader(f"Total Bayar: Rp {total_akhir:,}".replace(",", "."))
    
    if st.button("🗑️ Kosongkan Keranjang & Kembalikan Stok"):
        for beli in st.session_state.keranjang:
            st.session_state.produk[beli["index_produk"]]["stok"] += beli["jumlah"]
        st.session_state.keranjang = []
        st.rerun()

    st.write("---")
    nama_pembeli = st.text_input("Nama Pembeli:")
    pengiriman = st.selectbox("Metode Pengiriman:", ["Ambil Sendiri / COD Area Terdekat", "Kirim Kurir / Ekspedisi (Ongkir dicek admin)"])
    alamat = st.text_area("Alamat Lengkap / Patokan Rumah:")
    pembayaran = st.selectbox("Rencana Pembayaran:", ["Transfer Bank", "DANA / OVO / GoPay", "Bayar di Tempat (COD)"])

    # Cek laporan stok otomatis untuk dikirim ke WA Mama
    laporan_stok = ""
    for p in st.session_state.produk:
        if p["stok"] == 0:
            laporan_stok += f"\n⚠️ INFO STOK: {p['nama']} HABIS (0 pcs)!"
        elif p["stok"] <= 2:
            laporan_stok += f"\n⚠️ INFO STOK: {p['nama']} menipis (sisa {p['stok']} pcs)"

    nomor_wa = "6281234567890"  # Ganti dengan nomor WA Mama

    if nama_pembeli and alamat:
        pesan = (
            f"Halo CHENshop, saya *{nama_pembeli}* mau pesan:\n"
            f"{rincian_wa}\n\n"
            f"- Total Baju: {total_pcs} pcs\n"
            f"- Subtotal: Rp {subtotal_semua:,}\n"
            f"- Diskon Promo: -Rp {diskon:,}\n"
            f"*Total Akhir: Rp {total_akhir:,}*\n\n"
            f"📦 Pengiriman: {pengiriman}\n"
            f"🏠 Alamat: {alamat}\n"
            f"💳 Pembayaran: {pembayaran}"
            f"{laporan_stok}"
        ).replace(",", ".")
        
        link_wa = f"https://wa.me{nomor_wa}?text={urllib.parse.quote(pesan)}"
        st.link_button("📲 Kirim Pesanan ke WhatsApp Mama", link_wa)
    else:
        st.warning("Isi **Nama Pembeli** dan **Alamat Lengkap** dulu untuk memunculkan tombol pesan WhatsApp ya!")

st.write("---")
with st.expander("🔐 Panel Admin (Atur Stok Baju)"):
    sandi = st.text_input("Masukkan PIN Admin:", type="password")
    if sandi == "1234":
        pilih_restock = st.selectbox("Pilih Baju:", [p["nama"] for p in st.session_state.produk])
        tambah_qty = st.number_input("Tambah Jumlah Stok (+):", min_value=1, value=2)
        if st.button("✅ Tambah Stok Sekarang"):
            for p in st.session_state.produk:
                if p["nama"] == pilih_restock:
                    p["stok"] += tambah_qty
            st.rerun() 
