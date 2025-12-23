def input_valid(pesan, min_val, max_val):
    while True:
        try:
            val = int(input(pesan))
            if min_val <= val <= max_val:
                return val
            else:
                print(f"❌ INVALID! Masukkan {min_val} - {max_val}")
        except ValueError:
            print("❌ INVALID! Harus angka")


def pause():
    input("\n👉 Tekan ENTER untuk lanjut...\n")


# =======================
# KHUSUS BUNGA (ADA SALAH POSISI)
def hitung_bunga(nama, total, skor_masuk, skor_jatuh, skor_salah):
    print(f"\n--- {nama.upper()} ---")

    masuk = input_valid(f"{nama} masuk/berdiri (0-{total}): ", 0, total)

    if masuk == total:
        jatuh = salah = gagal = 0
    else:
        jatuh = input_valid(
            f"{nama} jatuh di area (0-{total - masuk}): ",
            0, total - masuk
        )

        if masuk + jatuh == total:
            salah = 0
            gagal = 0
        else:
            salah = input_valid(
                f"{nama} salah posisi (0-{total - masuk - jatuh}): ",
                0, total - masuk - jatuh
            )
            gagal = total - (masuk + jatuh + salah)

    skor = (
        masuk * skor_masuk +
        jatuh * skor_jatuh +
        salah * skor_salah
    )

    return masuk, jatuh, salah, gagal, skor


# =======================
# POHON & JAMUR (TANPA SALAH POSISI)
def hitung_objek(nama, total, skor_masuk, skor_jatuh):
    print(f"\n--- {nama.upper()} ---")

    masuk = input_valid(f"{nama} masuk (0-{total}): ", 0, total)

    if masuk == total:
        jatuh = gagal = 0
    else:
        jatuh = input_valid(
            f"{nama} jatuh (0-{total - masuk}): ",
            0, total - masuk
        )
        gagal = total - (masuk + jatuh)

    skor = (masuk * skor_masuk) + (jatuh * skor_jatuh)
    return masuk, jatuh, gagal, skor


def hitung_skor():
    total_skor = 0
    rekap = {}

    # =======================
    print("=== TUGAS 1: ROBOT KELUAR ===")
    robot = input_valid("Robot keluar (0-2): ", 0, 2)
    skor_robot = robot * 10
    total_skor += skor_robot

    rekap["Robot"] = (
        f"Robot keluar : {robot}\n"
        f"Skor robot   : {skor_robot}"
    )
    pause()

    # =======================
    print("=== TUGAS 2: BUNGA ===")

    t_m, t_j, t_s, t_g, skor_tulip = hitung_bunga(
        "Tulip", 6, 25, 10, 5
    )

    k_m, k_j, k_s, k_g, skor_kecil = hitung_bunga(
        "Bunga kecil", 6, 25, 10, 5
    )

    bonus_bunga = 50 if t_m == 6 and k_m == 6 else 0
    skor_bunga = skor_tulip + skor_kecil + bonus_bunga
    total_skor += skor_bunga

    rekap["Bunga"] = (
        "Tulip:\n"
        f"- Masuk/Berdiri : {t_m}\n"
        f"- Jatuh di area : {t_j}\n"
        f"- Salah posisi  : {t_s}\n"
        f"- Gagal         : {t_g}\n"
        f"- Skor Tulip   : {skor_tulip}\n\n"
        "Bunga kecil:\n"
        f"- Masuk/Berdiri : {k_m}\n"
        f"- Jatuh di area : {k_j}\n"
        f"- Salah posisi  : {k_s}\n"
        f"- Gagal         : {k_g}\n"
        f"- Skor          : {skor_kecil}\n\n"
        f"Bonus bunga    : {bonus_bunga}\n"
        f"Total skor bunga: {skor_bunga}"
    )
    pause()

    # =======================
    print("=== TUGAS 3: POHON ===")

    pb_m, pb_j, pb_g, skor_pb = hitung_objek(
        "Pohon besar", 5, 20, 10
    )

    pk_m, pk_j, pk_g, skor_pk = hitung_objek(
        "Pohon kecil", 8, 30, 10
    )

    bonus_pohon = 80 if pb_m == 5 and pk_m == 8 else 0
    skor_pohon = skor_pb + skor_pk + bonus_pohon
    total_skor += skor_pohon

    rekap["Pohon"] = (
        "Pohon besar:\n"
        f"- Masuk : {pb_m}\n"
        f"- Jatuh : {pb_j}\n"
        f"- Gagal : {pb_g}\n"
        f"- Skor  : {skor_pb}\n\n"
        "Pohon kecil:\n"
        f"- Masuk : {pk_m}\n"
        f"- Jatuh : {pk_j}\n"
        f"- Gagal : {pk_g}\n"
        f"- Skor  : {skor_pk}\n\n"
        f"Bonus pohon    : {bonus_pohon}\n"
        f"Total skor pohon: {skor_pohon}"
    )
    pause()

    # =======================
    print("=== TUGAS 4: JAMUR ===")

    jm_m, jm_j, jm_g, skor_jamur_dasar = hitung_objek(
        "Jamur", 8, 40, 10
    )

    bonus_jamur = 120 if jm_m == 8 else 0
    skor_jamur = skor_jamur_dasar + bonus_jamur
    total_skor += skor_jamur

    rekap["Jamur"] = (
        f"Masuk : {jm_m}\n"
        f"Jatuh : {jm_j}\n"
        f"Gagal : {jm_g}\n"
        f"Skor  : {skor_jamur_dasar}\n"
        f"Bonus : {bonus_jamur}\n"
        f"Total skor jamur: {skor_jamur}"
    )
    pause()

    # =======================
    print("\n=== REKAP AKHIR ===\n")
    for misi, data in rekap.items():
        print(f"{misi}:\n{data}\n")

    print("TOTAL SKOR AKHIR :", total_skor)


# =======================
# JALANKAN PROGRAM
hitung_skor()
