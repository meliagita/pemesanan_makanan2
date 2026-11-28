
import streamlit as st
import pandas as pd
import mysql.connector

# =================================
# KONEKSI DATABASE
# =================================

def koneksi():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="db_pemesanan_makanan"
    )


# =================================
# FUNGSI MENGAMBIL DATA
# =================================

def ambil_data():

    db = koneksi()

    df = pd.read_sql(
        "SELECT * FROM pesanan ORDER BY kode_pesanan DESC",
        db
    )

    db.close()

    return df


# =================================
# MENU UTAMA
# =================================

def tampilkan_menu():

    # DESAIN CSS

    st.markdown("""
    <style>

    .stApp {
        background-color: #F4F3ED;
    }

    [data-testid="stSidebar"] {
        background-color: #314D40;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    .hero {
        background-color: #314D40;
        padding: 30px;
        border-radius: 18px;
        color: white;
    }

    .hero h1 {
        color: white;
    }

    div.stButton > button {
        background-color: #496D57;
        color: white;
        border-radius: 10px;
        border: none;
    }

    </style>
    """, unsafe_allow_html=True)


    # =================================
    # SIDEBAR
    # =================================

    st.sidebar.title("🍽️ FoodOrder")

    st.sidebar.caption("FOOD ORDER MANAGEMENT")

    st.sidebar.write(
        f"Selamat datang, {st.session_state.username}"
    )

    pilihan = st.sidebar.radio(
        "MENU UTAMA",
        [
            "Dashboard",
            "Tambah Pesanan",
            "Lihat Data"
        ]
    )

    st.sidebar.markdown("---")

    if st.sidebar.button("🚪 Logout"):

        st.session_state.login = False
        st.session_state.username = ""

        st.rerun()


    # =================================
    # DASHBOARD
    # =================================

    if pilihan == "Dashboard":

        df = ambil_data()

        st.title("Dashboard FoodOrder")

        st.caption(
            "Sistem Informasi Manajemen Pemesanan Makanan"
        )

        st.markdown("""
<div style="background: linear-gradient(135deg, #162B22 0%, #0D1117 100%); border: 1px solid #2EA043; border-radius: 16px; padding: 30px; margin-bottom: 24px; box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);">
<span style="background-color: rgba(126, 231, 135, 0.15); color: #7EE787; padding: 5px 12px; border-radius: 20px; font-size: 12px; font-weight: 700; letter-spacing: 1px;">🍽️ WELCOME TO FOODORDER</span>
<h1 style="color: #FFFFFF; font-size: 32px; font-weight: 800; margin: 14px 0 8px 0; line-height: 1.2;">Kelola Pesanan Lebih Mudah.</h1>
<p style="color: #C9D1D9; font-size: 15px; margin-bottom: 24px; max-width: 650px; line-height: 1.6;">Catat, kelola, dan pantau seluruh transaksi pemesanan makanan pelanggan secara real-time dalam satu dasbor terpadu.</p>
<div style="display: flex; gap: 15px; flex-wrap: wrap;">
<div style="background-color: rgba(255, 255, 255, 0.04); border: 1px solid #30363D; border-radius: 10px; padding: 12px 18px; min-width: 140px;">
<div style="color: #8B949E; font-size: 12px;">Status Sistem</div>
<div style="color: #7EE787; font-size: 15px; font-weight: 700; margin-top: 2px;">● Aktif & Siap</div>
</div>
<div style="background-color: rgba(255, 255, 255, 0.04); border: 1px solid #30363D; border-radius: 10px; padding: 12px 18px; min-width: 140px;">
<div style="color: #8B949E; font-size: 12px;">Layanan</div>
<div style="color: #E6EDF3; font-size: 15px; font-weight: 700; margin-top: 2px;">Dine-In & Takeaway</div>
</div>
<div style="background-color: rgba(255, 255, 255, 0.04); border: 1px solid #30363D; border-radius: 10px; padding: 12px 18px; min-width: 140px;">
<div style="color: #8B949E; font-size: 12px;">Modul</div>
<div style="color: #E6EDF3; font-size: 15px; font-weight: 700; margin-top: 2px;">Manajemen Order</div>
</div>
</div>
</div>
""", unsafe_allow_html=True)




        # STATISTIK

        total = len(df)

        total_menu = (
            int(df["jumlah"].sum())
            if total > 0 else 0
        )

        pesanan_selesai = (
            int((df["status"] == "Selesai").sum())
            if total > 0 else 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "📋 Total Pesanan",
            total
        )

        col2.metric(
            "🍜 Total Makanan",
            total_menu
        )

        col3.metric(
            "✅ Pesanan Selesai",
            pesanan_selesai
        )


        # PESANAN TERBARU

        st.subheader("📋 Daftar Pesanan Terbaru")

        if not df.empty:

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "Belum ada data pesanan."
            )


    # =================================
    # TAMBAH PESANAN
    # =================================

    elif pilihan == "Tambah Pesanan":

        st.title("✨ Tambah Pesanan")

        st.caption(
            "Silakan masukkan data pemesanan makanan."
        )

        with st.container(border=True):

            with st.form("form_pesanan"):

                kode = st.text_input(
                    "Kode Pesanan",
                    placeholder="Contoh: PSN001"
                )

                nama = st.text_input(
                    "Nama Pelanggan",
                    placeholder="Masukkan nama pelanggan"
                )

                menu_makanan = st.selectbox(
                    "Pilih Menu Makanan",
                    [
                        "Nasi Goreng",
                        "Mie Goreng",
                        "Ayam Geprek",
                        "Soto Ayam",
                        "Bakso",
                        "Mie Ayam",
                        "Ayam Bakar",
                        "Sate Ayam",
                        "Es Teh",
                        "Jus Jeruk"
                    ]
                )

                jumlah = st.number_input(
                    "Jumlah Pesanan",
                    min_value=1,
                    step=1
                )

                status = st.selectbox(
                    "Status Pesanan",
                    [
                        "Menunggu",
                        "Diproses",
                        "Selesai",
                        "Dibatalkan"
                    ]
                )

                simpan = st.form_submit_button(
                    "💾 Simpan Pesanan",
                    use_container_width=True
                )


                if simpan:

                    if kode.strip() and nama.strip():

                        db = koneksi()
                        cursor = db.cursor()

                        try:

                            sql = """
                            INSERT INTO pesanan
                            (
                                kode_pesanan,
                                nama_pelanggan,
                                menu,
                                jumlah,
                                status
                            )
                            VALUES (%s, %s, %s, %s, %s)
                            """

                            nilai = (
                                kode.strip().upper(),
                                nama.strip(),
                                menu_makanan,
                                int(jumlah),
                                status
                            )

                            cursor.execute(sql, nilai)

                            db.commit()

                            st.success(
                                "Pesanan berhasil disimpan!"
                            )

                        except mysql.connector.IntegrityError:

                            st.error(
                                "Kode pesanan sudah digunakan!"
                            )

                        except mysql.connector.Error as e:

                            st.error(
                                f"Terjadi kesalahan: {e}"
                            )

                        finally:

                            cursor.close()
                            db.close()

                    else:

                        st.warning(
                            "Lengkapi kode pesanan dan nama pelanggan!"
                        )


    # =================================
    # LIHAT DATA PESANAN
    # =================================

    elif pilihan == "Lihat Data":

        st.title("📋 Data Pemesanan Makanan")

        st.caption(
            "Daftar seluruh transaksi pemesanan makanan."
        )

        df = ambil_data()

        if not df.empty:

            cari = st.text_input(
                "🔍 Cari Pesanan",
                placeholder="Cari kode, nama pelanggan, atau menu..."
            )

            if cari:

                hasil = df[
                    df.astype(str).apply(
                        lambda kolom: kolom.str.contains(
                            cari,
                            case=False,
                            na=False
                        )
                    ).any(axis=1)
                ]

            else:

                hasil = df


            st.dataframe(
                hasil,
                use_container_width=True,
                hide_index=True
            )

            st.success(
                f"Total data ditemukan: {len(hasil)}"
            )

            st.download_button(
                "📥 Download Data Pesanan",
                hasil.to_csv(index=False).encode("utf-8"),
                file_name="data_pesanan.csv",
                mime="text/csv"
            )

        else:

            st.info(
                "Belum ada data pemesanan makanan."
            )
