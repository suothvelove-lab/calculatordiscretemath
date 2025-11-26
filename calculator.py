import streamlit as st

st.set_page_config(page_title="Kalkulator Sederhana", layout="centered")

st.title("🧮 Kalkulator Sederhana")

# Input angka
num1 = st.number_input("Masukkan angka pertama:", value=0.0)
num2 = st.number_input("Masukkan angka kedua:", value=0.0)

# Pilih operasi
operasi = st.selectbox(
    "Pilih operasi:",
    ["Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)"]
)

# Tombol Hitung
if st.button("Hitung"):
    if operasi == "Tambah (+)":
        hasil = num1 + num2
    elif operasi == "Kurang (-)":
        hasil = num1 - num2
    elif operasi == "Kali (×)":
        hasil = num1 * num2
    elif operasi == "Bagi (÷)":
        if num2 == 0:
            hasil = "Error: pembagian dengan nol!"
        else:
            hasil = num1 / num2

    st.success(f"Hasil: {hasil}")
