
import streamlit as st
from core import rekap_laporan_kegiatan, CoreError

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Rekap Laporan Kegiatan",
    page_icon="📋",
    layout="centered"
)

st.title("📋 Rekap & Klasifikasi Laporan Kegiatan")

st.caption(
    "Aplikasi AI untuk membantu merangkum dan "
    "mengklasifikasikan laporan kegiatan organisasi atau UMKM."
)

st.write(
    "Masukkan laporan kegiatan pada kotak di bawah ini, "
    "kemudian tekan tombol Analisis Laporan."
)

# ==========================================
# 2. MENYIAPKAN SESSION STATE
# ==========================================

if "laporan_input" not in st.session_state:
    st.session_state["laporan_input"] = ""

if "hasil_terakhir" not in st.session_state:
    st.session_state["hasil_terakhir"] = None

# ==========================================
# 3. CONTOH INPUT
# ==========================================

CONTOH_LAPORAN = """
Divisi acara telah menyelesaikan persiapan seminar
kewirausahaan. Kegiatan telah dilaksanakan dengan baik,
tetapi terdapat kendala pada perlengkapan suara.
Untuk kegiatan berikutnya, divisi perlengkapan perlu
melakukan pengecekan peralatan lebih awal.
"""

def isi_contoh():
    st.session_state["laporan_input"] = CONTOH_LAPORAN

with st.sidebar:
    st.header("Petunjuk Penggunaan")

    st.markdown(
        """
        1. Masukkan laporan kegiatan.
        2. Klik tombol Analisis Laporan.
        3. Tunggu proses analisis AI.
        4. Periksa hasil rekap yang ditampilkan.
        """
    )

    st.button(
        "Isi Contoh Laporan",
        on_click=isi_contoh
    )

    st.info(
        "Catatan: Hasil analisis AI harus diperiksa "
        "kembali oleh pengurus inti."
    )

# ==========================================
# 4. AREA INPUT LAPORAN
# ==========================================

laporan = st.text_area(
    "Masukkan Laporan Kegiatan",
    height=180,
    placeholder=(
        "Contoh: Kegiatan seminar telah dilaksanakan "
        "oleh divisi acara..."
    ),
    key="laporan_input"
)


# ==========================================
# 5. TOMBOL ANALISIS DAN LOADING
# ==========================================

if st.button("Analisis Laporan", type="primary"):

    st.session_state["hasil_terakhir"] = None

    if not laporan.strip():

        st.warning(
            "Laporan tidak boleh kosong. "
            "Silakan masukkan laporan terlebih dahulu."
        )

    else:

        with st.spinner("AI sedang menganalisis laporan..."):

            try:
                hasil = rekap_laporan_kegiatan(laporan)

                st.session_state["hasil_terakhir"] = hasil

            except (CoreError, ValueError, TypeError) as exc:

                st.error(
                    f"Analisis belum berhasil: {exc}"
                )

            except Exception:

                st.error(
                    "Terjadi kesalahan yang tidak terduga. "
                    "Silakan coba kembali."
                )

# ==========================================
# 6. MENAMPILKAN HASIL ANALISIS
# ==========================================

if st.session_state["hasil_terakhir"] is not None:

    hasil = st.session_state["hasil_terakhir"]

    st.divider()
    st.subheader("📊 Hasil Rekap Laporan")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Nama Kegiatan / Divisi**")
        st.info(hasil["nama_kegiatan_atau_divisi"])

    with col2:
        st.markdown("**Ringkasan Progres**")
        st.info(hasil["ringkasan_progres"])

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("**Status Kendala**")

        if hasil["status_kendala"] == "Ada":
            st.warning(hasil["status_kendala"])

        elif hasil["status_kendala"] == "Tidak Ada":
            st.success(hasil["status_kendala"])

        else:
            st.info(hasil["status_kendala"])

    with col4:
        st.markdown("**Kebutuhan Tindak Lanjut**")
        st.info(hasil["kebutuhan_tindak_lanjut"])

    # Pengingat Human-in-the-Loop

    if hasil["status_kendala"] == "Ada":

        st.warning(
            "Perhatian: Laporan memiliki kendala. "
            "Pengurus inti harus melakukan verifikasi "
            "sebelum menentukan tindak lanjut."
        )

    else:

        st.info(
            "Hasil ekstraksi tetap perlu ditinjau "
            "oleh pengurus inti sebelum digunakan."
        )

    # JSON untuk pemeriksaan teknis

    with st.expander("Lihat Data Teknis (JSON)"):

        st.json(hasil)