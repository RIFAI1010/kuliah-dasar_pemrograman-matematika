# Rencana — Program Belajar Rumus Matematika dengan Python

## Tujuan dan kriteria selesai

Program Python di terminal ini membantu pengguna mempelajari rumus Bangun Datar, Faktorial, Matriks, dan Pangkat. Pengguna dapat memilih materi, melihat rumus, membaca pembahasan soal, atau menghitung dengan angka yang dimasukkan sendiri.

Program memenuhi tujuannya ketika semua materi bisa dibuka, pembahasan memperlihatkan cara memakai rumus, dan hasil cocok dengan perhitungan manual. Pengguna bisa mencoba beberapa perhitungan dalam satu sesi, kembali ke halaman rumus atau menu utama, dan keluar dari program.

## Konteks dan keputusan

- Modul perkuliahan menjadi rujukan teknik Python. PDF Materi Rumus menjadi sumber rumus dan contoh soal. Angka pada contoh Trapesium disesuaikan agar panjang sisi dan tinggi konsisten.
- Bangun datar mencakup Persegi, Persegi panjang, Segitiga, Lingkaran, Jajar genjang, dan Trapesium. Program menghitung luas dan keliling. Lingkaran memakai π = 22/7 dan hasil bangun datar ditampilkan dengan dua angka desimal.
- Program menggunakan satu file [main.py](main.py) dengan input, percabangan, perulangan, list, dan fungsi sederhana. Matriks disimpan sebagai list dua dimensi untuk penjumlahan, pengurangan, dan perkalian.

### Alur di terminal

```text
Menu utama
├─ Bangun datar atau Matriks → pilih rumus
├─ Faktorial atau Pangkat → langsung ke halaman rumus
│
│  Di halaman rumus
│  ├─ Lihat contoh soal dan penjelasan → baca pembahasan
│  ├─ Gunakan rumus → masukkan angka → lihat substitusi dan hasil
│  │  └─ Saat mengisi angka, ketik K → kembali ke halaman rumus
│  ├─ Kembali (Bangun datar dan Matriks) → kembali ke daftar rumus
│  └─ Kembali ke menu awal → buka menu utama
│
└─ Keluar dari program
```

Judul **Saat ini** menampilkan jalur lengkap dengan awalan **Menu utama** pada semua materi. Contohnya **Menu utama > Bangun datar > Trapesium > Hasil hitung** dan **Menu utama > Matriks > Perkalian**.

| Halaman | Navigasi |
| --- | --- |
| **Daftar rumus** pada Bangun datar dan Matriks | **0. Kembali ke menu awal** membuka menu utama. |
| **Rumus** pada Bangun datar dan Matriks | **3. Kembali** membuka daftar rumus dalam materi itu. **0. Kembali ke menu awal** membuka menu utama. |
| **Rumus** pada Faktorial dan Pangkat | **0. Kembali ke menu awal** membuka menu utama. |
| **Masukkan angka** pada semua materi | Ketik **K** pada isian angka untuk membatalkan perhitungan dan menampilkan lagi halaman rumus. Pada Matriks, **K** tersedia saat mengisi ordo maupun elemen. |
| **Contoh soal** pada semua materi | **1. Kembali** membuka lagi halaman rumus yang sama. **0. Kembali ke menu awal** langsung membuka menu utama. |
| **Hasil hitung** pada semua materi | **1. Kembali** membuka lagi halaman rumus yang sama. **0. Kembali ke menu awal** membuka menu utama. |

## Langkah eksekusi

1. **Cocokkan contoh dengan materi.** Dari PDF Materi Rumus, catat rumus, data yang diketahui, satuan, hal yang ditanyakan, dan jawaban manual.
2. **Susun menu di `main.py`.** Gunakan `while` untuk menampilkan menu lagi dan `if`/`elif`/`else` untuk memilih materi atau tindakan. Bandingkan pilihan menu sebagai teks karena `input()` mengembalikan teks. Jika pilihan tidak tersedia, tampilkan pesan singkat dan minta pengguna memilih lagi.
3. **Tulis perhitungan per rumus.** Fungsi menerima angka sebagai parameter dan mengembalikan hasil dengan `return`. Untuk Bangun Datar, terjemahkan rumus ke operasi aritmatika. Untuk Faktorial, gunakan `for` dan `range()` dengan hasil awal `1`. Untuk Matriks, simpan tiap baris dalam list dan gunakan perulangan untuk mengolah elemen sesuai operasi. Untuk Pangkat, gunakan `**` sesuai contoh modul.
4. **Isi pilihan Lihat contoh soal dan penjelasan.** Tampilkan pertanyaan, data yang diketahui, substitusi angka ke dalam rumus, dan jawaban beserta satuannya jika ada. Gunakan fungsi hitung yang sama untuk contoh dan kalkulator. Setelah pembahasan, tampilkan **Kembali** dan **Kembali ke menu awal**.
5. **Hubungkan pilihan Gunakan rumus dengan fungsi hitung.** Periksa masukan **K** sebelum mengubah teks dengan `int()` atau `float()`. Jika pengguna memasukkan angka, tampilkan angka di dalam rumus beserta hasilnya. Pada matriks, tampilkan operasi untuk setiap elemen hasil. Tangani kesalahan konversi dengan `except ValueError` dan gunakan `if` untuk memeriksa syarat seperti faktorial mulai dari nol dan kecocokan ordo matriks.
6. **Uji alur lengkap.** Lihat contoh, pilih **Kembali** ke halaman rumus, masukkan data sendiri, lalu uji **Kembali ke menu awal** sebelum memilih materi lain atau keluar.

## Bahan belajar

| Konsep | Kegunaan di program | Rujukan |
| --- | --- | --- |
| `input()` dan `print()` | Membaca pilihan atau angka, lalu menampilkan rumus dan hasil. | [P02, hlm. PDF 9–11](../894/894-P02.pdf) |
| `int()`, `float()`, dan operator | Mengubah masukan teks menjadi bilangan dan menjalankan operasi matematika. | [P03, hlm. PDF 16–17 dan 25–27](../894/894-P03.pdf) |
| `if`, `elif`, `else` | Menentukan tindakan dari pilihan pengguna dan memeriksa syarat rumus. | [P04, hlm. PDF 5–9](../894/894-P04.pdf) |
| `while`, `for`, dan `range()` | Mengulang menu, mengalikan bilangan pada faktorial, dan mengunjungi elemen matriks. | [P05, hlm. PDF 2–9](../894/894-P05.pdf) |
| List dan indeks | Menyimpan baris matriks. Pada `A[i][j]`, `i` memilih baris dan `j` memilih kolom. | [P06, hlm. PDF 2–3](../894/894-P06.pdf) dan [P07, hlm. PDF 4](../894/894-P07.pdf) |
| `def`, parameter, `return` | Menerima nilai, menghitung, dan mengembalikan hasil agar fungsi yang sama bisa dipakai untuk contoh dan kalkulator. | [P09, hlm. PDF 2–6](../894/894-P09.pdf) |
| `try` dan `except ValueError` | Menangani masukan seperti huruf ketika program meminta angka. | [P10, hlm. PDF 21–24](../894/894-P10.pdf) |
| Rumus dan langkah hitung | Memeriksa formula Bangun Datar, Faktorial, Matriks, dan Pangkat. | [Materi Rumus, hlm. tercetak 2–7](../Materi_Rumus_Dasar_Pemrograman_UBSI%20%281%29.pdf) |

**Cara menelusuri satu perhitungan.** Pada Lingkaran, program meminta jari-jari dalam cm, mengubah masukan teks menjadi `float`, lalu menghitung luas dan keliling. Jika jari-jari yang dimasukkan adalah `7`, program menampilkan `Luas = (22/7) x 7^2 = 154.00 cm^2`.

**Cara kerja fungsi `kembali()`.** Fungsi ini membaca pilihan navigasi setelah contoh soal atau hasil hitung pada semua materi. Pilihan **1** membuat perulangan menampilkan lagi halaman rumus yang sama. Pilihan **0** mengakhiri menu materi sehingga program menampilkan menu utama. Pada halaman rumus Trapesium, **3. Kembali** membuka daftar bangun datar.

**Cara membatalkan isian.** Jika pengguna mengetik **K**, fungsi pembaca angka mengembalikan `None`. Menu mendeteksi nilai ini, membuang isian yang sudah dimasukkan, lalu mengulang halaman rumus. Saat pengguna mencoba lagi, program meminta angka dari awal.

**Pertanyaan untuk latihan presentasi.** Mengapa menu memakai `while`, sedangkan perkalian faktorial cocok memakai `for`? Mengapa pilihan menu bisa dibaca sebagai teks, sedangkan ukuran bangun perlu dikonversi menjadi angka? Bagaimana satu fungsi hitung bisa dipakai dalam dua pilihan tindakan?

## Verifikasi

Jalankan `python main.py` dari folder proyek. Gunakan angka dari contoh dan perhitungan manual sebagai pembanding.

| Pemeriksaan | Hasil yang diharapkan |
| --- | --- |
| Buka semua materi | Judul dimulai dengan **Menu utama**. Halaman rumus menampilkan arti variabel dan pilihan tindakan. Pada Faktorial dan Pangkat, pilihan untuk keluar dari halaman rumus adalah **0. Kembali ke menu awal**. |
| Lihat contoh untuk tiap rumus | Langkah, hasil, dan satuan sesuai data contoh yang ditampilkan. Setelah pembahasan, pilihannya **1. Kembali** dan **0. Kembali ke menu awal**. |
| Masukkan ulang angka dari contoh lewat **Gunakan rumus** | Angka muncul di dalam rumus dan hasilnya sama dengan pembahasan. Untuk matriks, periksa langkah hitung setiap elemen. |
| Coba pilihan menu yang salah atau ketik huruf X di isian angka | Program memberi pesan dan meminta ulang pilihan atau angka. |
| Ketik **K** setelah mengisi sebagian angka | Program kembali ke halaman rumus. Saat memilih **Gunakan rumus** lagi, isian dimulai dari awal. Coba juga saat mengisi ordo, elemen A, dan elemen B pada Matriks. |
| Cek faktorial nol dan negatif | `0!` menghasilkan `1`. Bilangan negatif mendapat pesan bahwa faktorial memerlukan bilangan bulat mulai dari nol. |
| Cek syarat ordo pada operasi matriks yang tersedia | Penjumlahan atau pengurangan memerlukan ordo sama. Perkalian memerlukan jumlah kolom matriks pertama sama dengan jumlah baris matriks kedua. |
| Pilih **1. Kembali** dari contoh soal | Program menampilkan lagi halaman rumus yang sama. |
| Pilih **1. Kembali** dari hasil hitung pada setiap materi | Halaman hasil hanya menampilkan **1. Kembali** dan **0. Kembali ke menu awal**. Pilihan **1** membuka halaman rumus yang sama. Misalnya, dari hasil Trapesium, rumus luas dan keliling Trapesium tampil lagi. |
| Pilih **0. Kembali ke menu awal** | Program langsung menampilkan daftar empat materi. |
| Pilih **Keluar dari program** dari menu utama | Program mengakhiri sesi. |

## Risiko dan pemulihan

Jika hasil berbeda dari perhitungan manual, periksa angka yang dimasukkan, substitusi rumus, nilai π, dan pembulatan yang tercatat di bagian **Konteks dan keputusan**. Untuk matriks, periksa juga ordo dan posisi setiap elemen yang dihitung.
