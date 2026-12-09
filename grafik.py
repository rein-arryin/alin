"""
Modul visualisasi bidang koordinat Kartesius 2D (Matplotlib).
Berisi fungsi pembuat grafik beserta helper format & pelabelan titik.
"""

import matplotlib.pyplot as plt

NAMA_BANGUN = {
    0: "Kosong",
    1: "Titik",
    2: "Ruas Garis",
    3: "Segitiga",
    4: "Segiempat",
    5: "Segilima",
    6: "Segienam",
    7: "Segitujuh",
    8: "Segidelapan",
    9: "Segisembilan",
    10: "Segisepuluh",
}


def label_titik(indeks: int) -> str:
    """Menghasilkan label titik A-Z, lalu P27, P28, dst."""
    if indeks < 26:
        return chr(ord("A") + indeks)
    return f"P{indeks + 1}"


def nama_bangun(jumlah: int) -> str:
    return NAMA_BANGUN.get(jumlah, f"Poligon ({jumlah} Titik)")


def fmt_angka(nilai) -> str:
    """Format angka agar rapi."""
    dibulatkan = round(float(nilai), 2)
    if abs(dibulatkan) < 1e-9:
        dibulatkan = 0.0
    if dibulatkan.is_integer():
        return str(int(dibulatkan))
    return f"{dibulatkan:.2f}".rstrip("0").rstrip(".")


def pisah_xy(daftar_titik, tutup: bool = False):
    xs = [p[0] for p in daftar_titik]
    ys = [p[1] for p in daftar_titik]
    if tutup and len(daftar_titik) >= 3:
        xs.append(daftar_titik[0][0])
        ys.append(daftar_titik[0][1])
    return xs, ys


def hitung_rentang_sumbu(pts1, pts2):
    """
    Menghitung rentang sumbu BERBENTUK PERSEGI (rentang X = rentang Y) dengan padding
    proporsional, sehingga semua titik, O(0,0), dan label selalu muat di dalam grafik.
    """
    semua = pts1 + pts2
    xs = [p[0] for p in semua] + [0]
    ys = [p[1] for p in semua] + [0]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    span = max(max_x - min_x, max_y - min_y, 10.0)
    pad = max(3.0, span * 0.22)
    sisi = span + 2 * pad

    cx = (min_x + max_x) / 2.0
    cy = (min_y + max_y) / 2.0
    return cx - sisi / 2.0, cx + sisi / 2.0, cy - sisi / 2.0, cy + sisi / 2.0


def posisi_label(x: float, y: float, xmin: float, xmax: float, ymin: float, ymax: float, preferensi: str):
    """Menentukan offset & alignment label agar selalu berada di dalam area grafik."""
    span_x = max(1.0, xmax - xmin)
    span_y = max(1.0, ymax - ymin)
    if preferensi == "awal":
        dx = 8 if x < xmin + 0.22 * span_x else -8
        ha = "left" if x < xmin + 0.22 * span_x else "right"
        dy = 10 if y < ymin + 0.22 * span_y else -14
        va = "bottom" if y < ymin + 0.22 * span_y else "top"
    else:
        dx = -8 if x > xmax - 0.22 * span_x else 8
        ha = "right" if x > xmax - 0.22 * span_x else "left"
        dy = -14 if y > ymax - 0.22 * span_y else 10
        va = "top" if y > ymax - 0.22 * span_y else "bottom"
    return (dx, dy), ha, va


def buat_grafik(
    titik_awal,
    titik_hasil,
    mode: str,
    judul_mode: str,
    tampilkan_panah: bool,
    tampilkan_garis_asal: bool,
):
    fig, ax = plt.subplots(figsize=(7.4, 6.6), dpi=130)
    fig.patch.set_facecolor("#FFFFFF")
    n = len(titik_awal)
    nama = nama_bangun(n)
    xmin, xmax, ymin, ymax = hitung_rentang_sumbu(titik_awal, titik_hasil)

    # Latar belakang putih bersih, border halus & grid
    ax.set_facecolor("#FFFFFF")
    for spine in ax.spines.values():
        spine.set_edgecolor("#FCA5A5")
        spine.set_linewidth(1.1)

    ax.axhline(0, color="#374151", lw=1.25, zorder=2)
    ax.axvline(0, color="#374151", lw=1.25, zorder=2)
    ax.grid(True, linestyle="--", color="#E5E7EB", alpha=0.95, zorder=1)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.tick_params(colors="#4B5563", labelsize=8.5)
    ax.set_xlabel("Sumbu X", fontsize=10, fontweight="bold", color="#7F1D1D", labelpad=8)
    ax.set_ylabel("Sumbu Y", fontsize=10, fontweight="bold", color="#7F1D1D", labelpad=8)
    ax.set_title(
        f"{judul_mode}   •   {nama} ({n} Titik)",
        fontsize=11.5,
        fontweight="bold",
        color="#991B1B",
        pad=12,
    )

    # Titik pusat O(0, 0)
    ax.scatter([0], [0], color="#4B5563", s=32, zorder=3)
    ax.annotate(
        "O(0,0)",
        xy=(0, 0),
        xytext=(5, -12),
        textcoords="offset points",
        color="#4B5563",
        fontsize=8,
        fontweight="semibold",
    )

    if n == 0:
        ax.text(
            0,
            0,
            "Belum ada titik.\nKlik '+ Tambah Titik' di panel kiri untuk memulai.",
            ha="center",
            va="center",
            fontsize=10.5,
            color="#991B1B",
            bbox=dict(boxstyle="round,pad=0.7", facecolor="#FEF2F2", edgecolor="#FCA5A5"),
        )
        fig.tight_layout(pad=1.4)
        return fig

    # Garis bantu dari titik asal O(0, 0) untuk mode Dilatasi
    if tampilkan_garis_asal and mode == "Dilatasi":
        for (x0, y0), (x1, y1) in zip(titik_awal, titik_hasil):
            ax.plot([0, x0], [0, y0], color="#FCA5A5", lw=1.1, ls=":", alpha=0.95, zorder=2)
            ax.plot([0, x1], [0, y1], color="#FCA5A5", lw=1.1, ls=":", alpha=0.95, zorder=2)

    ada_perubahan = any(
        p0[0] != p1[0] or p0[1] != p1[1]
        for p0, p1 in zip(titik_awal, titik_hasil)
    )

    # Gambar objek awal (putih bertepi merah / merah muda putus-putus)
    x0s, y0s = pisah_xy(titik_awal, tutup=True)
    if n == 1:
        ax.scatter(
            x0s,
            y0s,
            facecolors="#FFFFFF",
            edgecolors="#DC2626",
            linewidths=2.2,
            s=115,
            zorder=5,
            label="Titik Awal",
        )
    else:
        if n >= 3:
            ax.fill(x0s, y0s, color="#FEE2E2", alpha=0.38, zorder=3)
        ax.plot(
            x0s,
            y0s,
            color="#F87171",
            lw=2.1,
            ls="--",
            marker="o",
            markersize=7.5,
            markerfacecolor="#FFFFFF",
            markeredgecolor="#DC2626",
            markeredgewidth=1.8,
            zorder=5,
            label="Objek Awal",
        )

    for i, (x, y) in enumerate(titik_awal):
        lbl = label_titik(i)
        teks_awal = (
            f"{lbl}({fmt_angka(x)}, {fmt_angka(y)})"
            if ada_perubahan
            else f"{lbl}={lbl}'({fmt_angka(x)}, {fmt_angka(y)})"
        )
        xytext_a, ha_a, va_a = posisi_label(x, y, xmin, xmax, ymin, ymax, "awal")
        ax.annotate(
            teks_awal,
            xy=(x, y),
            xytext=xytext_a,
            textcoords="offset points",
            ha=ha_a,
            va=va_a,
            color="#B91C1C",
            fontsize=8.5,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFFFFF", edgecolor="#FCA5A5", alpha=0.95),
            zorder=7,
        )

    # Gambar hasil transformasi (merah solid)
    x1s, y1s = pisah_xy(titik_hasil, tutup=True)
    if ada_perubahan:
        if n == 1:
            ax.scatter(
                x1s,
                y1s,
                color="#DC2626",
                edgecolors="#FFFFFF",
                linewidths=1.4,
                marker="s",
                s=115,
                zorder=6,
                label=f"Hasil {mode}",
            )
        else:
            if n >= 3:
                ax.fill(x1s, y1s, color="#DC2626", alpha=0.18, zorder=3)
            ax.plot(
                x1s,
                y1s,
                color="#DC2626",
                lw=2.4,
                marker="s",
                markersize=7.2,
                markeredgecolor="#FFFFFF",
                markeredgewidth=1.0,
                zorder=6,
                label=f"Hasil {mode}",
            )

        for i, ((x0_i, y0_i), (x1_i, y1_i)) in enumerate(zip(titik_awal, titik_hasil)):
            lbl = label_titik(i)
            if tampilkan_panah and (x0_i != x1_i or y0_i != y1_i):
                ax.annotate(
                    "",
                    xy=(x1_i, y1_i),
                    xytext=(x0_i, y0_i),
                    arrowprops=dict(
                        arrowstyle="-|>",
                        color="#991B1B",
                        lw=1.5,
                        ls="--",
                        shrinkA=5,
                        shrinkB=5,
                    ),
                    zorder=4,
                )
            xytext_h, ha_h, va_h = posisi_label(x1_i, y1_i, xmin, xmax, ymin, ymax, "hasil")
            ax.annotate(
                f"{lbl}'({fmt_angka(x1_i)}, {fmt_angka(y1_i)})",
                xy=(x1_i, y1_i),
                xytext=xytext_h,
                textcoords="offset points",
                ha=ha_h,
                va=va_h,
                color="#7F1D1D",
                fontsize=8.5,
                fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#FEF2F2", edgecolor="#DC2626", alpha=0.95),
                zorder=7,
            )
    else:
        ax.scatter(
            [p[0] for p in titik_hasil],
            [p[1] for p in titik_hasil],
            facecolors="none",
            edgecolors="#991B1B",
            s=195,
            linewidths=2.2,
            zorder=6,
            label=f"Hasil {mode} (Berimpit)",
        )

    ax.legend(
        loc="best",
        frameon=True,
        facecolor="#FFFFFF",
        edgecolor="#FCA5A5",
        framealpha=0.96,
        fontsize=9,
    )
    fig.tight_layout(pad=1.4)
    return fig
