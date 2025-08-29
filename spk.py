import streamlit as st
st.markdown(
    """
    <style>
        .stApp {
            background-color: #FFFFE0; /* light yellow */
        }
    </style>
    """,
    unsafe_allow_html=True
)
# Judul apk
st.title("Perhitungan Cepat")

# Kalkulator 
st.subheader("🧮 Kalkulator")
col1, col2, col3 = st.columns([2, 1, 2])
with col1:
    a = st.number_input("Masukkan Angka Pertama", value=0.0, key="a")
with col2:
    operator = st.radio("Operator", ["➕", "➖", "✖️", "➗"], horizontal=True)
with col3:
    b = st.number_input("Masukkan Angka kedua", value=0.0, key="b")
if st.button("Hitung"):
    if operator == "➕":
        hasil = a + b
    elif operator == "➖":
        hasil = a - b
    elif operator == "✖️":
        hasil = a * b
    elif operator == "➗":
        hasil = a / b if b != 0 else "Error: Dibagi 0!"
    st.hasil(f"Hasil: {hasil}")
# line
st.divider()

# Konversi Suhu
st.subheader("🌡️ Konversi Suhu")
col4, col5, col6 = st.columns(3)

with col4:
    satuan_awal = st.selectbox("Dari 🔽", ["Celcius", "Reamur", "Fahrenheit"])
with col5:
    nilai = st.number_input("Masukkan nilai suhu", value=0.0, key="nilai")
with col6:
    satuan_tujuan = st.selectbox("Ke 🔼", ["Celcius", "Reamur", "Fahrenheit"])
def konversi_suhu(nilai, asal, tujuan):
    if asal == "Celcius":
        c = nilai
    elif asal == "Reamur":
        c = nilai * 5/4
    elif asal == "Fahrenheit":
        c = (nilai - 32) * 5/9

    if tujuan == "Celcius":
        return c
    elif tujuan == "Reamur":
        return c * 4/5
    elif tujuan == "Fahrenheit":
        return (c * 9/5) + 32
if st.button("Konversi"):
    hasil = konversi_suhu(nilai, satuan_awal, satuan_tujuan)
    st.hasill(f"Hasil: {hasil:.2f} {satuan_tujuan}")

# line
st.divider()

# Deret Fibonacci
st.subheader("🔢 Deret Fibonacci")

n = st.number_input("Masukkan jumlah bilangan Fibonacci", min_value=1, step=1, value=5)

def fibonacci(n):
    hasil = []
    a, b = 0, 1
    for _ in range(n):
        hasil.append(a)
        a, b = b, a + b
    return hasil

if st.button("Hasilkan"):
    deret = fibonacci(n)
    st.write("Deret Fibonacci:")
    st.hasill(deret)
