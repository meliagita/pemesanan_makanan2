
import streamlit as st
import mysql.connector
import hashlib
import menu

st.set_page_config(
    page_title="FoodOrder Login",
    page_icon="🍽️",
    layout="centered"
)

# ==================================
# KONEKSI DATABASE MYSQL LARAGON
# ==================================

def koneksi_server():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        port=3306
    )


def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        port=3306,
        database="db_pemesanan_makanan"
    )


# ==================================
# MEMBUAT DATABASE DAN TABEL
# ==================================

def siapkan_database():

    db = koneksi_server()
    cursor = db.cursor()

    cursor.execute("""
        CREATE DATABASE IF NOT EXISTS db_pemesanan_makanan
    """)

    cursor.close()
    db.close()

    db = koneksi()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pengguna (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            password_hash VARCHAR(64) NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pesanan (
            kode_pesanan VARCHAR(20) PRIMARY KEY,
            nama_pelanggan VARCHAR(100) NOT NULL,
            menu VARCHAR(100) NOT NULL,
            jumlah INT NOT NULL,
            status VARCHAR(30) NOT NULL
        )
    """)

    db.commit()
    cursor.close()
    db.close()


# ==================================
# HASH PASSWORD
# ==================================

def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


# ==================================
# SESSION LOGIN
# ==================================

if "login" not in st.session_state:
    st.session_state.login = False

if "username" not in st.session_state:
    st.session_state.username = ""


# ==================================
# DESAIN APLIKASI
# ==================================

st.markdown("""
<style>
    /* Background utama dengan gradasi hitam elegan */
    .stApp {
        background: linear-gradient(135deg, #0D1117 0%, #161B22 100%);
        color: #E6EDF3;
    }

    /* Warna judul agar kontras dan modern */
    h1, h2, h3 {
        color: #7EE787;
        font-weight: 700;
    }

    /* Styling tombol dengan efek glow halus */
    div.stButton > button {
        background-color: #238636;
        color: #FFFFFF;
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        height: 45px;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    div.stButton > button:hover {
        background-color: #2EA043;
        color: #FFFFFF;
        box-shadow: 0 4px 15px rgba(46, 160, 67, 0.4);
        transform: translateY(-2px);
    }

    /* Styling Form dengan efek kartu gelap & border tipis */
    [data-testid="stForm"] {
        background-color: #161B22;
        padding: 25px;
        border-radius: 14px;
        border: 1px solid #30363D;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
    }
</style>
""", unsafe_allow_html=True)



# ==================================
# MENYIAPKAN DATABASE
# ==================================

try:
    siapkan_database()

except mysql.connector.Error as e:
    st.error("Database MySQL tidak dapat diakses!")
    st.code(str(e))
    st.stop()


# ==================================
# JIKA SUDAH LOGIN
# ==================================

if st.session_state.login:

    st.sidebar.success(
        f"Login sebagai {st.session_state.username}"
    )

    if st.sidebar.button("Logout"):

        st.session_state.login = False
        st.session_state.username = ""

        st.rerun()

    menu.tampilkan_menu()


# ==================================
# JIKA BELUM LOGIN
# ==================================

else:

    st.markdown(
        "<h1 style='text-align:center;'>🍽️ FoodOrder</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;'>"
        "Food Ordering Management System"
        "</p>",
        unsafe_allow_html=True
    )

    tab1, tab2 = st.tabs(
        ["🔐 Login", "📝 Register"]
    )


    # ==================================
    # LOGIN
    # ==================================

    with tab1:

        st.subheader("Selamat Datang!")

        username = st.text_input(
            "Username",
            key="login_user"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_pass"
        )

        if st.button(
            "Login",
            use_container_width=True
        ):

            if username and password:

                db = koneksi()
                cursor = db.cursor()

                cursor.execute("""
                    SELECT password_hash
                    FROM pengguna
                    WHERE username = %s
                """, (username,))

                data = cursor.fetchone()

                cursor.close()
                db.close()

                if data and data[0] == hash_password(password):

                    st.session_state.login = True
                    st.session_state.username = username

                    st.success("Login berhasil!")

                    st.rerun()

                else:

                    st.error(
                        "Username atau password salah!"
                    )

            else:

                st.warning(
                    "Isi username dan password!"
                )


    # ==================================
    # REGISTER
    # ==================================

    with tab2:

        st.subheader("Buat Akun Baru")

        username_baru = st.text_input(
            "Buat Username",
            key="reg_user"
        )

        password_baru = st.text_input(
            "Buat Password",
            type="password",
            key="reg_pass"
        )

        konfirmasi = st.text_input(
            "Konfirmasi Password",
            type="password",
            key="reg_confirm"
        )

        if st.button(
            "Register",
            use_container_width=True
        ):

            if not username_baru or not password_baru:

                st.warning(
                    "Semua data harus diisi!"
                )

            elif len(password_baru) < 6:

                st.warning(
                    "Password minimal 6 karakter!"
                )

            elif password_baru != konfirmasi:

                st.error(
                    "Konfirmasi password tidak cocok!"
                )

            else:

                db = koneksi()
                cursor = db.cursor()

                try:

                    sql = """
                    INSERT INTO pengguna
                    (username, password_hash)
                    VALUES (%s, %s)
                    """

                    cursor.execute(
                        sql,
                        (
                            username_baru,
                            hash_password(password_baru)
                        )
                    )

                    db.commit()

                    st.success(
                        "Registrasi berhasil! Silakan login."
                    )

                except mysql.connector.IntegrityError:

                    st.error(
                        "Username sudah digunakan!"
                    )

                finally:

                    cursor.close()
                    db.close()
