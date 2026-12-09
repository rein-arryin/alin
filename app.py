"""
Aplikasi Web Interaktif Visualisasi Transformasi Vektor 2D (Translasi & Dilatasi)
Menggunakan Streamlit, Matplotlib, dan perhitungan vektor murni (tanpa matriks & tanpa NumPy).
"""

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from grafik import buat_grafik, fmt_angka, label_titik, nama_bangun
from perhitungan import dilatasi, translasi


def inisialisasi_state():
    if "titik" not in st.session_state:
        # Mulai langsung dengan Titik A agar visualisasi langsung terlihat
        st.session_state.titik = [{"id": 0, "x": 2, "y": 3}]
        st.session_state.next_id = 1
    else:
        for pt in st.session_state.titik:
            pt["x"] = int(round(pt["x"]))
            pt["y"] = int(round(pt["y"]))
            for prefix, val in (("x", pt["x"]), ("y", pt["y"])):
                key = f"{prefix}_{pt['id']}"
                if key in st.session_state and not isinstance(st.session_state[key], int):
                    st.session_state[key] = int(round(st.session_state[key]))

    for key, default in (("trans_a", 3), ("trans_b", 2), ("dil_k", 2)):
        if key not in st.session_state:
            st.session_state[key] = default
        elif not isinstance(st.session_state[key], int):
            st.session_state[key] = int(round(st.session_state[key]))


def siapkan_widget_parameter(nama: str, min_slider: int, max_slider: int):
    """Menjaga nilai slider dan input manual (int) tetap sinkron meski berpindah mode."""
    k_slider = f"slider_{nama}"
    k_input = f"input_{nama}"
    nilai = int(round(st.session_state[nama]))
    if k_slider not in st.session_state or not isinstance(st.session_state[k_slider], int):
        st.session_state[k_slider] = max(min_slider, min(max_slider, nilai))
    if k_input not in st.session_state or not isinstance(st.session_state[k_input], int):
        st.session_state[k_input] = nilai


def sync_dari_slider(nama: str):
    nilai = int(st.session_state[f"slider_{nama}"])
    st.session_state[nama] = nilai
    st.session_state[f"input_{nama}"] = nilai


def sync_dari_input(nama: str, min_slider: int, max_slider: int):
    nilai = int(st.session_state[f"input_{nama}"])
    st.session_state[nama] = nilai
    st.session_state[f"slider_{nama}"] = max(min_slider, min(max_slider, nilai))


def tambah_titik():
    daftar = st.session_state.titik
    n = len(daftar)
    if n == 0:
        x_baru, y_baru = 2, 3
    elif n == 1:
        x_baru, y_baru = int(daftar[0]["x"]) + 3, int(daftar[0]["y"])
    elif n == 2:
        x_baru = (int(daftar[0]["x"]) + int(daftar[1]["x"])) // 2
        y_baru = int(daftar[0]["y"]) + 3
    else:
        x_baru, y_baru = int(daftar[-1]["x"]) + 2, int(daftar[-1]["y"]) - 1

    pid = st.session_state.next_id
    st.session_state.titik.append({"id": pid, "x": int(x_baru), "y": int(y_baru)})
    st.session_state.next_id += 1


def hapus_titik(pid: int):
    st.session_state.titik = [p for p in st.session_state.titik if p["id"] != pid]
    st.session_state.pop(f"x_{pid}", None)
    st.session_state.pop(f"y_{pid}", None)


def hapus_terakhir():
    if st.session_state.titik:
        terakhir = st.session_state.titik.pop()
        st.session_state.pop(f"x_{terakhir['id']}", None)
        st.session_state.pop(f"y_{terakhir['id']}", None)


def muat_contoh(daftar_koordinat):
    for p in st.session_state.titik:
        st.session_state.pop(f"x_{p['id']}", None)
        st.session_state.pop(f"y_{p['id']}", None)

    titik_baru = []
    for x, y in daftar_koordinat:
        pid = st.session_state.next_id
        titik_baru.append({"id": pid, "x": int(x), "y": int(y)})
        st.session_state.next_id += 1
    st.session_state.titik = titik_baru


def reset_semua():
    muat_contoh([(2, 3)])
    st.session_state.trans_a = 3
    st.session_state.trans_b = 2
    st.session_state.dil_k = 2
    st.session_state.slider_trans_a = 3
    st.session_state.input_trans_a = 3
    st.session_state.slider_trans_b = 2
    st.session_state.input_trans_b = 2
    st.session_state.slider_dil_k = 2
    st.session_state.input_dil_k = 2


def fmt_kurung(nilai: int) -> str:
    """Membungkus angka negatif dengan tanda kurung agar operasi aritmatika mudah dibaca."""
    return f"({nilai})" if nilai < 0 else str(nilai)


def deskripsi_geser(nilai: int, positif: str, negatif: str) -> str:
    if nilai > 0:
        return f"bergeser **{nilai} satuan ke {positif}**"
    if nilai < 0:
        return f"bergeser **{abs(nilai)} satuan ke {negatif}**"
    return "**tidak bergeser** (0 satuan)"


def render_langkah_perhitungan(mode: str, titik_awal, titik_hasil, a: int, b: int, k: int):
    """Menampilkan penjelasan langkah demi langkah yang rinci untuk setiap titik."""
    if mode == "Translasi":
        st.markdown(
            f"**Rumus Umum Translasi:** setiap titik awal $\\vec{{p}} = (x, y)$ "
            f"ditambah vektor geser $\\vec{{t}} = ({a}, {b})$."
        )
        st.latex(rf"\vec{{p}}' = \vec{{p}} + \vec{{t}} = (x + {fmt_kurung(a)},\; y + {fmt_kurung(b)})")
        st.caption(
            f"Arti vektor geser: sumbu X {deskripsi_geser(a, 'kanan', 'kiri')}, "
            f"sumbu Y {deskripsi_geser(b, 'atas', 'bawah')}."
        )
    else:
        st.markdown(
            f"**Rumus Umum Dilatasi (Pusat $O(0, 0)$):** setiap koordinat titik awal "
            f"$\\vec{{p}} = (x, y)$ dikalikan faktor skala $k = {k}$."
        )
        st.latex(rf"\vec{{p}}' = k \cdot \vec{{p}} = ({fmt_kurung(k)} \cdot x,\; {fmt_kurung(k)} \cdot y)")
        if abs(k) > 1:
            arti_k = f"jarak ke pusat $O(0,0)$ diperbesar **{abs(k)} kali**" + (
                " dan arah dibalik melewati $O(0,0)$." if k < 0 else "."
            )
        elif abs(k) == 1:
            arti_k = "ukuran objek tetap" + (
                " dan dicerminkan terhadap pusat $O(0,0)$." if k < 0 else " (posisi tidak berubah)."
            )
        else:
            arti_k = "seluruh titik diproyeksikan tepat ke titik pusat $O(0,0)$."
        st.caption(f"Arti faktor skala $k = {k}$: {arti_k}")

    for idx, ((x0, y0), (x1, y1)) in enumerate(zip(titik_awal, titik_hasil)):
        lbl = label_titik(idx)
        x0_i, y0_i = int(x0), int(y0)
        x1_i, y1_i = int(x1), int(y1)

        with st.container(border=True):
            st.markdown(
                f'<span class="point-badge">{lbl}</span> &nbsp; '
                f'<b>Titik {lbl}({x0_i}, {y0_i}) &rarr; {lbl}\'({x1_i}, {y1_i})</b>',
                unsafe_allow_html=True,
            )
            if mode == "Translasi":
                st.markdown(
                    f"1. **Diketahui:** koordinat awal $x = {x0_i}$, $y = {y0_i}$ dengan vektor geser $a = {a}$, $b = {b}$.\n"
                    f"2. **Hitung $x'$:** $x' = x + a = {x0_i} + {fmt_kurung(a)} = {x1_i}$\n"
                    f"3. **Hitung $y'$:** $y' = y + b = {y0_i} + {fmt_kurung(b)} = {y1_i}$\n"
                    f"4. **Hasil akhir:** **{lbl}'({x1_i}, {y1_i})**"
                )
            else:
                st.markdown(
                    f"1. **Diketahui:** koordinat awal $x = {x0_i}$, $y = {y0_i}$ dengan faktor skala $k = {k}$.\n"
                    f"2. **Hitung $x'$:** $x' = k \\times x = {k} \\times {fmt_kurung(x0_i)} = {x1_i}$\n"
                    f"3. **Hitung $y'$:** $y' = k \\times y = {k} \\times {fmt_kurung(y0_i)} = {y1_i}$\n"
                    f"4. **Hasil akhir:** **{lbl}'({x1_i}, {y1_i})**"
                )


def terapkan_gaya_kustom():
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #FFFFFF;
        }
        header[data-testid="stHeader"] {
            background: transparent;
        }
        .block-container {
            padding-top: 3.4rem;
            padding-bottom: 1.5rem;
            padding-left: 2rem;
            padding-right: 2rem;
            max-width: 100%;
        }
        .header-bar {
            background: linear-gradient(135deg, #991B1B 0%, #DC2626 55%, #EF4444 100%);
            padding: 1.05rem 1.4rem;
            border-radius: 12px;
            color: #FFFFFF;
            margin-bottom: 1rem;
            box-shadow: 0 6px 20px rgba(220, 38, 38, 0.2);
        }
        .header-title {
            font-size: 1.4rem;
            font-weight: 700;
            margin: 0;
            letter-spacing: -0.01em;
        }
        .header-desc {
            font-size: 0.88rem;
            margin: 0.25rem 0 0 0;
            color: rgba(255, 255, 255, 0.94);
        }
        .section-heading {
            font-size: 0.98rem;
            font-weight: 700;
            color: #991B1B;
            margin-bottom: 0.35rem;
        }
        .param-label {
            font-size: 0.86rem;
            font-weight: 600;
            color: #7F1D1D;
            margin-top: 0.25rem;
            margin-bottom: 0.1rem;
        }
        .formula-card {
            background: #FEF2F2;
            border-left: 4px solid #DC2626;
            border-radius: 8px;
            padding: 0.5rem 0.8rem;
            margin: 0.55rem 0 0.2rem 0;
            font-size: 0.88rem;
            color: #7F1D1D;
        }
        .formula-card code {
            background: #FFFFFF;
            color: #B91C1C;
            padding: 0.1rem 0.35rem;
            border-radius: 4px;
            border: 1px solid #FECACA;
        }
        .point-badge {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 28px;
            height: 28px;
            border-radius: 7px;
            background: #DC2626;
            color: #FFFFFF;
            font-weight: 700;
            font-size: 0.84rem;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-color: #FECACA !important;
            background-color: #FFFFFF;
        }
        @media (max-width: 768px) {
            .block-container {
                padding-top: 3.2rem;
                padding-left: 0.75rem;
                padding-right: 0.75rem;
            }
            /* Pertahankan baris nested (Titik | X | Y | Hapus, slider+input, tombol aksi) tetap sejajar di mobile */
            div[data-testid="stColumn"] div[data-testid="stHorizontalBlock"],
            div[data-testid="column"] div[data-testid="stHorizontalBlock"] {
                flex-direction: row !important;
                flex-wrap: nowrap !important;
                gap: 0.35rem !important;
                align-items: center !important;
            }
            div[data-testid="stColumn"] div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"],
            div[data-testid="column"] div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
                min-width: 0 !important;
                width: auto !important;
                max-width: none !important;
                flex-shrink: 1 !important;
            }
            div[data-testid="stColumn"] div[data-testid="stNumberInput"] div[data-baseweb="input"],
            div[data-testid="column"] div[data-testid="stNumberInput"] div[data-baseweb="input"] {
                min-width: 0 !important;
            }
            /* Sembunyikan tombol +/- bawaan number_input di layar kecil agar kolom X & Y tetap lega */
            div[data-testid="stColumn"] div[data-testid="stNumberInput"] button,
            div[data-testid="column"] div[data-testid="stNumberInput"] button {
                display: none !important;
            }
            div[data-testid="stColumn"] div[data-testid="stButton"] button,
            div[data-testid="column"] div[data-testid="stButton"] button {
                padding: 0.32rem 0.3rem !important;
                font-size: 0.76rem !important;
                min-height: 2.2rem !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# --- Konfigurasi Halaman ---
st.set_page_config(
    page_title="Visualisasi Translasi & Dilatasi Vektor 2D",
    page_icon="◈",
    layout="wide",
)
inisialisasi_state()
terapkan_gaya_kustom()

# --- Header ---
st.markdown(
    """
    <div class="header-bar">
        <div class="header-title">Visualisasi Translasi & Dilatasi Vektor 2D</div>
        <p class="header-desc">
            Pilih mode transformasi, atur parameter dengan slider atau input manual, lalu kelola koordinat titik secara langsung.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

col_kontrol, col_visual = st.columns([1.0, 1.85], gap="large")

# --- Panel Kiri: Kontrol & Input ---
with col_kontrol:
    with st.container(border=True):
        st.markdown('<div class="section-heading">1. Mode & Parameter Transformasi</div>', unsafe_allow_html=True)
        mode = st.radio(
            "Jenis Transformasi",
            options=["Translasi", "Dilatasi"],
            horizontal=True,
            label_visibility="collapsed",
        )

        if mode == "Translasi":
            siapkan_widget_parameter("trans_a", -10, 10)
            siapkan_widget_parameter("trans_b", -10, 10)

            st.markdown('<div class="param-label">a (Geser X)</div>', unsafe_allow_html=True)
            ca_s, ca_i = st.columns([2.1, 1.0], vertical_alignment="center")
            ca_s.slider(
                "Slider a",
                min_value=-10,
                max_value=10,
                step=1,
                key="slider_trans_a",
                label_visibility="collapsed",
                on_change=sync_dari_slider,
                args=("trans_a",),
            )
            ca_i.number_input(
                "Input manual a",
                step=1,
                format="%d",
                key="input_trans_a",
                label_visibility="collapsed",
                on_change=sync_dari_input,
                args=("trans_a", -10, 10),
            )

            st.markdown('<div class="param-label">b (Geser Y)</div>', unsafe_allow_html=True)
            cb_s, cb_i = st.columns([2.1, 1.0], vertical_alignment="center")
            cb_s.slider(
                "Slider b",
                min_value=-10,
                max_value=10,
                step=1,
                key="slider_trans_b",
                label_visibility="collapsed",
                on_change=sync_dari_slider,
                args=("trans_b",),
            )
            cb_i.number_input(
                "Input manual b",
                step=1,
                format="%d",
                key="input_trans_b",
                label_visibility="collapsed",
                on_change=sync_dari_input,
                args=("trans_b", -10, 10),
            )

            a = int(st.session_state.trans_a)
            b = int(st.session_state.trans_b)
            st.markdown(
                f'<div class="formula-card"><b>Rumus:</b> <code>p\' = p + t</code> = '
                f'<code>(x + {a}, y + {b})</code></div>',
                unsafe_allow_html=True,
            )
            judul_mode = f"Translasi Vektor  t = ({a}, {b})"
        else:
            siapkan_widget_parameter("dil_k", -5, 5)

            st.markdown('<div class="param-label">k (Faktor Skala)</div>', unsafe_allow_html=True)
            ck_s, ck_i = st.columns([2.1, 1.0], vertical_alignment="center")
            ck_s.slider(
                "Slider k",
                min_value=-5,
                max_value=5,
                step=1,
                key="slider_dil_k",
                label_visibility="collapsed",
                on_change=sync_dari_slider,
                args=("dil_k",),
            )
            ck_i.number_input(
                "Input manual k",
                step=1,
                format="%d",
                key="input_dil_k",
                label_visibility="collapsed",
                on_change=sync_dari_input,
                args=("dil_k", -5, 5),
            )

            k = int(st.session_state.dil_k)
            if abs(k) > 1:
                ket_k = "Memperbesar objek" + (" & membalik arah terhadap O(0,0)" if k < 0 else "")
            elif abs(k) == 1:
                ket_k = "Ukuran tetap" + (" (tercermin terhadap O(0,0))" if k < 0 else " (posisi tetap)")
            else:
                ket_k = "Semua titik menuju pusat O(0,0)"

            st.markdown(
                f'<div class="formula-card"><b>Rumus:</b> <code>p\' = {k} × p</code> '
                f'<br><small>{ket_k}</small></div>',
                unsafe_allow_html=True,
            )
            judul_mode = f"Dilatasi Vektor  k = {k}"

    with st.container(border=True):
        st.markdown('<div class="section-heading">2. Daftar Koordinat Titik</div>', unsafe_allow_html=True)
        st.caption("Ubah X & Y (bilangan bulat) agar titik langsung tampil di grafik, atau tambah titik baru.")

        if st.session_state.titik:
            h_lbl, h_x, h_y, h_del = st.columns([0.65, 1.9, 1.9, 0.75])
            h_lbl.caption("Titik")
            h_x.caption("X")
            h_y.caption("Y")
            h_del.caption("")

        for idx, pt in enumerate(st.session_state.titik):
            lbl = label_titik(idx)
            kx = f"x_{pt['id']}"
            ky = f"y_{pt['id']}"
            if kx not in st.session_state:
                st.session_state[kx] = int(pt["x"])
            if ky not in st.session_state:
                st.session_state[ky] = int(pt["y"])

            c_lbl, c_x, c_y, c_del = st.columns([0.65, 1.9, 1.9, 0.75], vertical_alignment="center")
            c_lbl.markdown(f'<span class="point-badge">{lbl}</span>', unsafe_allow_html=True)
            x_val = c_x.number_input(
                f"X {lbl}",
                step=1,
                format="%d",
                key=kx,
                label_visibility="collapsed",
            )
            y_val = c_y.number_input(
                f"Y {lbl}",
                step=1,
                format="%d",
                key=ky,
                label_visibility="collapsed",
            )
            pt["x"] = int(x_val)
            pt["y"] = int(y_val)
            c_del.button(
                "✕",
                key=f"hapus_{pt['id']}",
                help=f"Hapus titik {lbl}",
                use_container_width=True,
                on_click=hapus_titik,
                args=(pt["id"],),
            )

        b_add, b_pop, b_rst = st.columns([1.45, 1.15, 0.9])
        b_add.button(
            "+ Tambah Titik",
            type="primary",
            use_container_width=True,
            on_click=tambah_titik,
        )
        b_pop.button(
            "Hapus Akhir",
            use_container_width=True,
            disabled=(len(st.session_state.titik) == 0),
            on_click=hapus_terakhir,
        )
        b_rst.button(
            "Reset",
            use_container_width=True,
            on_click=reset_semua,
        )

        st.caption("Contoh bentuk cepat:")
        p1, p2, p3, p4 = st.columns(4)
        p1.button("Titik", use_container_width=True, on_click=muat_contoh, args=([(2, 3)],))
        p2.button("Garis", use_container_width=True, on_click=muat_contoh, args=([(1, 2), (5, 4)],))
        p3.button(
            "Segitiga",
            use_container_width=True,
            on_click=muat_contoh,
            args=([(1, 1), (5, 1), (3, 4)],),
        )
        p4.button(
            "Persegi",
            use_container_width=True,
            on_click=muat_contoh,
            args=([(1, 1), (4, 1), (4, 4), (1, 4)],),
        )

    with st.container(border=True):
        st.markdown('<div class="section-heading">3. Opsi Visualisasi</div>', unsafe_allow_html=True)
        o1, o2 = st.columns(2)
        tampilkan_panah = o1.checkbox("Panah perpindahan (P → P')", value=True)
        tampilkan_garis_asal = o2.checkbox(
            "Garis proyeksi dari O(0,0)",
            value=(mode == "Dilatasi"),
            disabled=(mode != "Dilatasi"),
        )

# --- Perhitungan Vektor Murni ---
titik_awal = [(int(pt["x"]), int(pt["y"])) for pt in st.session_state.titik]
if mode == "Translasi":
    titik_hasil = translasi(titik_awal, a, b)
else:
    titik_hasil = dilatasi(titik_awal, k)

# --- Panel Kanan: Grafik & Detail Perhitungan ---
with col_visual:
    with st.container(border=True):
        fig = buat_grafik(
            titik_awal=titik_awal,
            titik_hasil=titik_hasil,
            mode=mode,
            judul_mode=judul_mode,
            tampilkan_panah=tampilkan_panah,
            tampilkan_garis_asal=tampilkan_garis_asal,
        )
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    if len(titik_awal) > 0:
        if mode == "Translasi" and a == 0 and b == 0:
            st.info("Vektor geser t = (0, 0), sehingga hasil translasi berimpit dengan objek awal.")
        elif mode == "Dilatasi" and k == 1:
            st.info("Faktor skala k = 1, sehingga hasil dilatasi berimpit dengan objek awal.")

        tab_tabel, tab_langkah = st.tabs(["Tabel Koordinat", "Langkah Perhitungan"])

        with tab_tabel:
            baris_tabel = []
            for idx, ((x0, y0), (x1, y1)) in enumerate(zip(titik_awal, titik_hasil)):
                lbl = label_titik(idx)
                if mode == "Translasi":
                    proses = f"({fmt_angka(x0)}, {fmt_angka(y0)}) + ({a}, {b})"
                else:
                    proses = f"{k} × ({fmt_angka(x0)}, {fmt_angka(y0)})"

                baris_tabel.append(
                    {
                        "Titik": lbl,
                        "Koordinat Awal": f"({fmt_angka(x0)}, {fmt_angka(y0)})",
                        "Operasi Vektor": proses,
                        "Hasil Transformasi": f"{lbl}'({fmt_angka(x1)}, {fmt_angka(y1)})",
                    }
                )

            df_hasil = pd.DataFrame(baris_tabel)
            st.dataframe(df_hasil, use_container_width=True, hide_index=True)

        with tab_langkah:
            render_langkah_perhitungan(
                mode=mode,
                titik_awal=titik_awal,
                titik_hasil=titik_hasil,
                a=a if mode == "Translasi" else 0,
                b=b if mode == "Translasi" else 0,
                k=k if mode == "Dilatasi" else 1,
            )
