# app.py

import streamlit as st
import datetime

# Ambil tahun sekarang secara dinamis
# Lebih baik menggunakan tahun saat ini daripada tahun tetap (2025) untuk aplikasi deployment
TAHUN_SEKARANG = datetime.datetime.now().year

def hitung_usia(tahun_lahir, tahun_sekarang=TAHUN_SEKARANG):
    """Menghitung usia (hanya tahun) berdasarkan tahun lahir."""
    
    # Memastikan tahun lahir adalah angka dan lebih kecil dari tahun sekarang
    if tahun_lahir > tahun_sekarang:
        return "Tahun lahir tidak valid (melebihi tahun sekarang)"
        
    usia = tahun_sekarang - tahun_lahir
    return usia

# --- Tampilan Aplikasi Streamlit ---

st.title("🔢 Aplikasi Penghitung Usia Sederhana")
st.write(f"Tahun yang digunakan untuk perhitungan adalah tahun saat ini: **{TAHUN_SEKARANG}**")

# Input Tahun Lahir menggunakan widget number_input
# Menetapkan nilai default, batas minimum, dan format.
tahun_lahir_input = st.number_input(
    "Masukkan Tahun Lahir Anda:",
    min_value=1900,  # Batas minimum yang wajar
    max_value=TAHUN_SEKARANG, # Batas maksimum adalah tahun saat ini
    value=2000,      # Nilai default
    step=1,          # Langkah perubahan
    format="%d"      # Memastikan input adalah integer
)

# Konversi input ke integer
thn_lahir = int(tahun_lahir_input)

# Tombol untuk memicu perhitungan
if st.button("Hitung Usia"):
    # Panggil fungsi hitung_usia
    usia_saat_ini = hitung_usia(thn_lahir)
    
    st.markdown("---") # Garis pemisah
    
    # Menampilkan Output
    if isinstance(usia_saat_ini, int):
        st.success(f"🎉 Jika Anda lahir tahun **{thn_lahir}** dan sekarang adalah tahun **{TAHUN_SEKARANG}**, usia Anda adalah:")
        st.header(f"**{usia_saat_ini} tahun**")
    else:
        st.error(f"❌ **Kesalahan:** {usia_saat_ini}")