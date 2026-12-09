from vektor import kali_skalar, tambah_vektor

# Perhitungan Vektor Translasi
def translasi(titik, a, b):
    vektor_geser = (a, b)
    hasil_titik = []

    for p in titik:
        # p' = p + t
        hasil_titik.append(tambah_vektor(p, vektor_geser))

    return hasil_titik

# Perhitungan Vektor Dilatasi
def dilatasi(titik, k):
    hasil_titik = []

    for p in titik:
        # p' = k * p
        hasil_titik.append(kali_skalar(k, p))

    return hasil_titik