import streamlit as st

st.set_page_config(page_title="Kalkulator Estimasi Biaya Kos", page_icon="🏠")
st.title("🏠 Kalkulator Estimasi Biaya Kos per Bulan")
st.write("Hitung perkiraan pengeluaran bulanan anak kos secara praktis.")

# --- 4 WIDGET INPUT ---
sewa_bulanan = st.number_input(
    "1. Biaya Sewa Kamar per Bulan (Rp)",
    min_value=0,
    value=1200000,
    step=50000,
)

kwh_per_hari = st.number_input(
    "2. Pemakaian Listrik Harian (kWh)",
    min_value=0.0,
    value=2.5,
    step=0.5,
)

tarif_kwh = st.number_input(
    "3. Tarif Listrik per kWh (Rp)",
    min_value=0,
    value=1445,
    step=50,
)

opsi_tambahan = st.multiselect(
    "4. Biaya Tambahan Bulanan (opsional)",
    options=["Laundry", "Wi-Fi", "Air / Sampah", "Parkir"],
    default=["Laundry"],
)

# Dictionary harga standar tambahan (tanpa OOP)
harga_tambahan = {
    "Laundry": 120000,
    "Wi-Fi": 50000,
    "Air / Sampah": 35000,
    "Parkir": 50000,
}


# --- 1 FUNGSI BUATAN SENDIRI ---
def hitung_biaya_kos(sewa, kwh_harian, tarif, daftar_tambahan, kamus_harga):
    hari_sebulan = 30
    total_listrik = kwh_harian * tarif * hari_sebulan

    total_tambahan = 0
    rincian_tambahan = []

    # Loop untuk menghitung item tambahan yang dipilih
    for item in daftar_tambahan:
        biaya_item = kamus_harga.get(item, 0)
        total_tambahan += biaya_item
        rincian_tambahan.append(biaya_item)

    total_semua = sewa + total_listrik + total_tambahan
    return total_semua, total_listrik, total_tambahan, rincian_tambahan


total_biaya, biaya_listrik, biaya_tambahan, _ = hitung_biaya_kos(
    sewa_bulanan, kwh_per_hari, tarif_kwh, opsi_tambahan, harga_tambahan
)

# --- OUTPUT ST.METRIC ---
st.subheader("Ringkasan Estimasi")
col1, col2, col3 = st.columns(3)
col1.metric("Total Biaya / Bulan", f"Rp {total_biaya:,.0f}")
col2.metric("Estimasi Listrik (30 hari)", f"Rp {biaya_listrik:,.0f}")
col3.metric("Biaya Tambahan", f"Rp {biaya_tambahan:,.0f}")

# --- OUTPUT GRAFIK ---
st.subheader("Grafik Rincian Pengeluaran")
data_grafik = {
    "Kategori": ["Sewa Kamar", "Listrik", "Tambahan"],
    "Biaya (Rp)": [sewa_bulanan, biaya_listrik, biaya_tambahan],
}
st.bar_chart(data_grafik, x="Kategori", y="Biaya (Rp)")

# --- LOGIKA IF / ELSE ---
st.subheader("Evaluasi Pengeluaran")
if total_biaya < 1500000:
    st.success("Kategori **Hemat**: Biaya kos bulanan tergolong sangat terjangkau.")
elif total_biaya <= 2500000:
    st.info("Kategori **Menengah**: Pengeluaran berada di kisaran wajar untuk standar kos.")
else:
    st.warning("Kategori **Tinggi**: Pertimbangkan mematikan perangkat elektronik saat tidak dipakai atau kurangi opsi tambahan.")