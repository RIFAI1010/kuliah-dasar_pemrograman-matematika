def tampilkan_halaman(judul):
    garis = "=" * 64
    print("\n" + garis)
    print("Saat ini     |", judul)
    print(garis)


def pilih_menu(pilihan, teks_nol):
    nomor_valid = ["0"]
    for indeks in range(len(pilihan)):
        nomor = str(indeks + 1)
        print(nomor + ".", pilihan[indeks])
        nomor_valid.append(nomor)
    print("0.", teks_nol)

    while True:
        jawaban = input("Pilihan > ").strip()
        if jawaban in nomor_valid:
            return int(jawaban)
        print("Pilihan tidak tersedia. Masukkan salah satu nomor pada menu.")


def pilih_tindakan(tampilkan_opsi_kembali=True):
    print("\nPilih tindakan")
    pilihan = ["Lihat contoh soal dan penjelasan", "Gunakan rumus"]
    if tampilkan_opsi_kembali:
        pilihan.append("Kembali")
    return pilih_menu(pilihan, "Kembali ke menu awal")


def kembali():
    print()
    return pilih_menu(["Kembali"], "Kembali ke menu awal")


def tampilkan_isian(jalur):
    tampilkan_halaman(jalur + " > Masukkan angka")
    print("Ketik K untuk kembali ke halaman rumus.")


def baca_bilangan_bulat(pesan, minimum=None):
    while True:
        jawaban = input(pesan).strip()
        if jawaban.lower() == "k":
            return None
        try:
            angka = int(jawaban)
        except ValueError:
            print("Masukkan bilangan bulat.")
            continue

        if minimum is not None and angka < minimum:
            print("Masukkan bilangan bulat minimal", minimum)
        else:
            return angka


def baca_ukuran(nama):
    while True:
        jawaban = input(nama + " (cm) > ").strip()
        if jawaban.lower() == "k":
            return None
        try:
            ukuran = float(jawaban)
        except ValueError:
            print("Masukkan angka. Gunakan titik jika ada desimal.")
            continue

        if 0 < ukuran < float("inf"):
            return ukuran
        print("Ukuran harus berupa angka positif yang berhingga.")


def teks_bilangan(angka):
    teks = str(angka)
    if teks.endswith(".0"):
        teks = teks[:-2]
    if angka < 0:
        return "(" + teks + ")"
    return teks


# Nilai 22/7 mengikuti contoh lingkaran dengan jari-jari 7 cm pada modul.
PI = 22 / 7


def hitung_bangun_datar(bangun, ukuran):
    if bangun == "Persegi":
        sisi = ukuran[0]
        return sisi * sisi, 4 * sisi
    elif bangun == "Persegi panjang":
        panjang, lebar = ukuran
        return panjang * lebar, 2 * (panjang + lebar)
    elif bangun == "Segitiga":
        alas, tinggi, sisi_b, sisi_c = ukuran
        return alas * tinggi / 2, alas + sisi_b + sisi_c
    elif bangun == "Lingkaran":
        jari_jari = ukuran[0]
        return PI * jari_jari ** 2, 2 * PI * jari_jari
    elif bangun == "Jajar genjang":
        alas, tinggi, sisi_miring = ukuran
        return alas * tinggi, 2 * (alas + sisi_miring)
    else:
        sisi_a, sisi_b, tinggi, sisi_c, sisi_d = ukuran
        return (sisi_a + sisi_b) * tinggi / 2, sisi_a + sisi_b + sisi_c + sisi_d


def substitusi_ukuran(rumus, nama_ukuran, ukuran):
    for indeks in range(len(nama_ukuran)):
        simbol = nama_ukuran[indeks].split()[0]
        rumus = rumus.replace("{" + simbol + "}", teks_bilangan(ukuran[indeks]))
    return rumus.replace("{pi}", "(22/7)")


def menu_bangun_datar():
    pilihan = ["Persegi", "Persegi panjang", "Segitiga", "Lingkaran", "Jajar genjang", "Trapesium"]
    jalur = "Menu utama > Bangun datar"
    while True:
        tampilkan_halaman(jalur)
        nomor = pilih_menu(pilihan, "Kembali ke menu awal")
        if nomor == 0:
            return
        bangun = pilihan[nomor - 1]
        ke_menu_pilihan = menu_rumus_bangun_datar(bangun, jalur + " > " + bangun)
        if ke_menu_pilihan:
            return


def menu_rumus_bangun_datar(bangun, jalur):
    if bangun == "Persegi":
        nama_ukuran = ["s (panjang sisi)"]
        rumus_luas, rumus_keliling = "{s} x {s}", "4 x {s}"
        contoh = [5]
    elif bangun == "Persegi panjang":
        nama_ukuran = ["p (panjang)", "l (lebar)"]
        rumus_luas, rumus_keliling = "{p} x {l}", "2 x ({p} + {l})"
        contoh = [8, 3]
    elif bangun == "Segitiga":
        nama_ukuran = ["a (alas)", "t (tinggi)", "b (sisi kedua)", "c (sisi ketiga)"]
        rumus_luas, rumus_keliling = "{a} x {t} / 2", "{a} + {b} + {c}"
        contoh = [6, 4, 5, 5]
    elif bangun == "Lingkaran":
        nama_ukuran = ["r (jari-jari)"]
        rumus_luas, rumus_keliling = "{pi} x {r}^2", "2 x {pi} x {r}"
        contoh = [7]
    elif bangun == "Jajar genjang":
        nama_ukuran = ["a (alas)", "t (tinggi)", "b (sisi miring)"]
        rumus_luas, rumus_keliling = "{a} x {t}", "2 x ({a} + {b})"
        contoh = [8, 4, 5]
    else:
        nama_ukuran = ["a (sisi sejajar pertama)", "b (sisi sejajar kedua)", "t (tinggi)", "c (sisi ketiga)", "d (sisi keempat)"]
        rumus_luas, rumus_keliling = "({a} + {b}) x {t} / 2", "{a} + {b} + {c} + {d}"
        # Kedua sisi miring 5 cm berasal dari segitiga siku-siku 3-4-5.
        contoh = [10, 4, 4, 5, 5]

    while True:
        tampilkan_halaman(jalur)
        print("Luas =", rumus_luas.replace("{", "").replace("}", ""))
        print("Keliling =", rumus_keliling.replace("{", "").replace("}", ""))
        print("\nArti variabel")
        for nama in nama_ukuran:
            print("-", nama)
        if bangun == "Lingkaran":
            print("- pi = 22/7")

        tindakan = pilih_tindakan()
        if tindakan == 0:
            return True
        if tindakan == 3:
            return False

        if tindakan == 1:
            tampilkan_halaman(jalur + " > Contoh soal")
            print("Berapakah luas dan keliling", bangun.lower() + " dengan ukuran berikut?")
            for indeks in range(len(nama_ukuran)):
                print(nama_ukuran[indeks], "=", contoh[indeks], "cm")
            ukuran = contoh
            print()
        else:
            tampilkan_isian(jalur)
            ukuran = []
            for nama in nama_ukuran:
                nilai = baca_ukuran(nama)
                if nilai is None:
                    break
                ukuran.append(nilai)
            if len(ukuran) != len(nama_ukuran):
                continue
            tampilkan_halaman(jalur + " > Hasil hitung")

        luas, keliling = hitung_bangun_datar(bangun, ukuran)
        langkah_luas = substitusi_ukuran(rumus_luas, nama_ukuran, ukuran)
        langkah_keliling = substitusi_ukuran(rumus_keliling, nama_ukuran, ukuran)
        print("Luas = {} = {:.2f} cm^2".format(langkah_luas, luas))
        print("Keliling = {} = {:.2f} cm".format(langkah_keliling, keliling))

        if kembali() == 0:
            return True


def hitung_faktorial(n):
    hasil = 1
    for bilangan in range(1, n + 1):
        hasil = hasil * bilangan
    return hasil


def menu_faktorial():
    jalur = "Menu utama > Faktorial"
    while True:
        tampilkan_halaman(jalur)
        print("n! = n x (n - 1) x ... x 1")
        print("n adalah bilangan bulat mulai dari 0. Untuk n = 0, hasilnya 1.")

        tindakan = pilih_tindakan(False)
        if tindakan == 0:
            return

        if tindakan == 1:
            tampilkan_halaman(jalur + " > Contoh soal")
            print("Berapakah 5 faktorial?\n")
            n = 5
        else:
            tampilkan_isian(jalur)
            n = baca_bilangan_bulat("n > ", 0)
            if n is None:
                continue
            tampilkan_halaman(jalur + " > Hasil hitung")

        hasil = hitung_faktorial(n)
        if n <= 1:
            print("{}! = {}".format(n, hasil))
        elif n > 10:
            print("{}! = {} x {} x ... x 1 = {}".format(n, n, n - 1, hasil))
        else:
            faktor = []
            for bilangan in range(n, 0, -1):
                faktor.append(str(bilangan))
            print("{}! = {} = {}".format(n, " x ".join(faktor), hasil))

        if kembali() == 0:
            return


def baca_ordo_matriks(operasi):
    while True:
        print("\nMasukkan ordo matriks A dan B (baris x kolom).")
        nama_ukuran = ["baris A", "kolom A", "baris B", "kolom B"]
        ukuran = []
        for nama in nama_ukuran:
            nilai = baca_bilangan_bulat("Jumlah " + nama + " > ", 1)
            if nilai is None:
                return None
            ukuran.append(nilai)
        baris_a, kolom_a, baris_b, kolom_b = ukuran

        if operasi == "Perkalian":
            if kolom_a == baris_b:
                return baris_a, kolom_a, baris_b, kolom_b
            print("Jumlah kolom A harus sama dengan jumlah baris B.")
        else:
            if baris_a == baris_b and kolom_a == kolom_b:
                return baris_a, kolom_a, baris_b, kolom_b
            print("Ordo A dan B harus sama.")


def baca_matriks(nama, jumlah_baris, jumlah_kolom):
    matriks = []
    print("\nMasukkan elemen matriks", nama, "sebagai bilangan bulat.")
    for i in range(jumlah_baris):
        baris = []
        for j in range(jumlah_kolom):
            pesan = "{} (baris {}, kolom {}) > ".format(nama, i + 1, j + 1)
            nilai = baca_bilangan_bulat(pesan)
            if nilai is None:
                return None
            baris.append(nilai)
        matriks.append(baris)
    return matriks


def hitung_matriks(operasi, matriks_a, matriks_b):
    hasil = []
    langkah = []
    for i in range(len(matriks_a)):
        baris = []
        for j in range(len(matriks_b[0])):
            if operasi == "Penjumlahan":
                a, b = matriks_a[i][j], matriks_b[i][j]
                elemen = a + b
                rumus = teks_bilangan(a) + " + " + teks_bilangan(b)
            elif operasi == "Pengurangan":
                a, b = matriks_a[i][j], matriks_b[i][j]
                elemen = a - b
                rumus = teks_bilangan(a) + " - " + teks_bilangan(b)
            else:
                # k bergerak di sepanjang baris A dan kolom B secara bersamaan.
                elemen = 0
                suku = []
                for k in range(len(matriks_a[i])):
                    a, b = matriks_a[i][k], matriks_b[k][j]
                    elemen = elemen + a * b
                    suku.append("({} x {})".format(teks_bilangan(a), teks_bilangan(b)))
                rumus = " + ".join(suku)
            langkah.append("C[{}][{}] = {} = {}".format(i, j, rumus, elemen))
            baris.append(elemen)
        hasil.append(baris)
    return hasil, langkah


def tampilkan_matriks(judul, matriks):
    print(judul)
    for baris in matriks:
        print(baris)


def menu_matriks():
    pilihan = ["Penjumlahan", "Pengurangan", "Perkalian"]
    jalur = "Menu utama > Matriks"
    while True:
        tampilkan_halaman(jalur)
        nomor = pilih_menu(pilihan, "Kembali ke menu awal")
        if nomor == 0:
            return
        operasi = pilihan[nomor - 1]
        ke_menu_pilihan = menu_rumus_matriks(operasi, jalur + " > " + operasi)
        if ke_menu_pilihan:
            return


def menu_rumus_matriks(operasi, jalur):
    if operasi == "Penjumlahan":
        aturan = "C[i][j] = A[i][j] + B[i][j]"
        syarat = "Ordo A dan B harus sama."
    elif operasi == "Pengurangan":
        aturan = "C[i][j] = A[i][j] - B[i][j]"
        syarat = "Ordo A dan B harus sama."
    else:
        aturan = "C[i][j] = jumlah dari A[i][k] x B[k][j] untuk setiap k."
        syarat = "Jumlah kolom A harus sama dengan jumlah baris B."

    while True:
        tampilkan_halaman(jalur)
        print(aturan)
        print("C adalah matriks hasil. i adalah indeks baris dan j indeks kolom, mulai dari 0.")
        if operasi == "Perkalian":
            print("k adalah indeks kolom A sekaligus indeks baris B.")
        print(syarat)

        tindakan = pilih_tindakan()
        if tindakan == 0:
            return True
        if tindakan == 3:
            return False

        if tindakan == 1:
            tampilkan_halaman(jalur + " > Contoh soal")
            print("Berapakah hasil", operasi.lower(), "matriks A dengan matriks B?")
            matriks_a = [[1, 2], [3, 4]]
            matriks_b = [[5, 6], [7, 8]]
        else:
            tampilkan_isian(jalur)
            ordo = baca_ordo_matriks(operasi)
            if ordo is None:
                continue
            baris_a, kolom_a, baris_b, kolom_b = ordo
            matriks_a = baca_matriks("A", baris_a, kolom_a)
            if matriks_a is None:
                continue
            matriks_b = baca_matriks("B", baris_b, kolom_b)
            if matriks_b is None:
                continue
            tampilkan_halaman(jalur + " > Hasil hitung")

        hasil, langkah = hitung_matriks(operasi, matriks_a, matriks_b)
        tampilkan_matriks("Matriks A", matriks_a)
        tampilkan_matriks("\nMatriks B", matriks_b)
        print("\nSubstitusi tiap elemen")
        for baris in langkah:
            print(baris)
        tampilkan_matriks("\nMatriks hasil", hasil)

        if kembali() == 0:
            return True


def hitung_pangkat(basis, eksponen):
    return basis ** eksponen


def menu_pangkat():
    jalur = "Menu utama > Pangkat"
    while True:
        tampilkan_halaman(jalur)
        print("a^n = a dikali dengan dirinya sendiri sampai ada n faktor a.")
        print("a adalah basis (bilangan bulat) dan n adalah eksponen (bilangan bulat mulai dari 0).")
        print("Untuk eksponen 0, program mengikuti aturan Python dan menghasilkan 1.")

        tindakan = pilih_tindakan(False)
        if tindakan == 0:
            return

        if tindakan == 1:
            tampilkan_halaman(jalur + " > Contoh soal")
            print("Berapakah 2 pangkat 3?\n")
            basis = 2
            eksponen = 3
        else:
            tampilkan_isian(jalur)
            basis = baca_bilangan_bulat("Basis > ")
            if basis is None:
                continue
            eksponen = baca_bilangan_bulat("Eksponen > ", 0)
            if eksponen is None:
                continue
            tampilkan_halaman(jalur + " > Hasil hitung")

        hasil = hitung_pangkat(basis, eksponen)
        angka = teks_bilangan(basis)
        if eksponen <= 1:
            print("{}^{} = {}".format(angka, eksponen, hasil))
        elif eksponen > 10:
            print("{}^{} = {} x {} x ... x {} ({} faktor) = {}".format(
                angka, eksponen, angka, angka, angka, eksponen, hasil))
        else:
            faktor = []
            for indeks in range(eksponen):
                faktor.append(angka)
            print("{}^{} = {} = {}".format(angka, eksponen, " x ".join(faktor), hasil))

        if kembali() == 0:
            return


def menu_utama():
    materi = ["Bangun datar", "Faktorial", "Matriks", "Pangkat"]
    print("Belajar Rumus Matematika")
    while True:
        tampilkan_halaman("Menu utama")
        nomor = pilih_menu(materi, "Keluar dari program")
        if nomor == 0:
            print("Program selesai.")
            return
        elif nomor == 1:
            menu_bangun_datar()
        elif nomor == 2:
            menu_faktorial()
        elif nomor == 3:
            menu_matriks()
        else:
            menu_pangkat()


menu_utama()
