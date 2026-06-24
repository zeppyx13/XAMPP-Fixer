# FixXampp — MySQL Repair Tool

FixXampp adalah aplikasi sederhana untuk membantu memperbaiki masalah **MySQL XAMPP yang gagal start**, terutama kasus seperti:

```text
Error: MySQL shutdown unexpectedly.
This may be due to a blocked port, missing dependencies,
improper privileges, a crash, or a shutdown by another method.
```

Aplikasi ini dibuat untuk mengotomatisasi langkah manual yang biasanya dilakukan ketika folder `data` MySQL XAMPP bermasalah atau corrupt.
---
Dan bagi kalian yang masih betah di xampp gak mau pindah laragon
---

## Fungsi Utama

FixXampp membantu melakukan proses perbaikan MySQL XAMPP dengan cara:

1. Membuat cadangan folder `data` lama.
2. Mengganti folder `data` dengan isi folder `backup` bawaan XAMPP.
3. Mengembalikan folder database pengguna dari folder `data` lama.
4. Melewati folder sistem bawaan MySQL/XAMPP agar tidak salah timpa.
5. Mengembalikan file penting `ibdata1` dari folder `data` lama.

Dengan proses ini, MySQL yang sebelumnya mati setelah di-start dapat dicoba diperbaiki tanpa harus melakukan langkah manual satu per satu.

---

## Kapan Aplikasi Ini Digunakan?

Gunakan aplikasi ini jika MySQL di XAMPP mengalami kondisi seperti:

- MySQL tidak bisa start.
- MySQL sempat start lalu langsung mati lagi.
- Muncul pesan **MySQL shutdown unexpectedly**.
- Folder `data` MySQL dicurigai bermasalah.
- Kamu biasanya memperbaiki MySQL XAMPP dengan cara copy folder `backup` dan mengembalikan database lama secara manual.

---

## Cara Kerja Singkat

Secara teknis, aplikasi ini mengikuti alur perbaikan berikut:

```text
xampp/mysql/data      -> dicadangkan
xampp/mysql/backup    -> disalin menjadi data baru
database lama         -> disalin kembali ke data baru
ibdata1 lama          -> dikembalikan ke data baru
```

Folder yang tidak ikut disalin dari `data` lama:

```text
test
phpmyadmin
mysql
performance_schema
```

Folder tersebut dilewati karena termasuk folder sistem bawaan MySQL/XAMPP dan berisiko menyebabkan error jika ditimpa sembarangan.

---

## Download dan Instalasi

### Opsi 1 — Clone Repository

```bash
git clone https://github.com/zeppyx13/XAMPP-Fixer.git
cd XAMPP-Fixer
```

Repository:

```text
https://github.com/zeppyx13/XAMPP-Fixer.git
```

### Opsi 2 — Download File EXE

Kamu juga bisa langsung menjalankan file `.exe` dari folder `dist`:

```text
https://github.com/zeppyx13/XAMPP-Fixer/tree/main/dist/FixXampp.exe
```

---

## Cara Menggunakan

1. **Pastikan MySQL di XAMPP sudah benar-benar berhenti.**

   Buka XAMPP Control Panel, lalu pastikan MySQL dalam keadaan **Stop**.

2. **Jalankan aplikasi FixXampp.**

   Disarankan menjalankan aplikasi sebagai Administrator jika folder XAMPP berada di lokasi yang membutuhkan permission khusus.

3. **Pilih folder MySQL XAMPP.**

   Contoh:

   ```text
   F:\xampp75\mysql
   ```

   atau:

   ```text
   C:\xampp\mysql
   ```

4. **Pastikan status folder terdeteksi.**

   Aplikasi akan mengecek beberapa komponen penting seperti:

   - Folder `mysql`
   - Folder `data`
   - Folder `backup`
   - File `ibdata1`

5. **Klik tombol `Perbaiki MySQL`.**

6. **Konfirmasi proses perbaikan.**

   Aplikasi akan meminta konfirmasi agar pengguna memastikan MySQL sudah berhenti.

7. **Tunggu proses selesai.**

   Jangan tutup aplikasi ketika proses perbaikan sedang berjalan.

8. **Start ulang MySQL dari XAMPP Control Panel.**

   Jika proses berhasil, MySQL seharusnya bisa dijalankan kembali.

---

## Contoh Struktur Folder yang Benar

Pastikan folder MySQL XAMPP memiliki struktur seperti berikut:

```text
xampp/
└── mysql/
    ├── backup/
    ├── data/
    ├── bin/
    └── ...
```

Aplikasi membutuhkan folder:

```text
mysql/backup
mysql/data
mysql/data/ibdata1
```

---

## Catatan Penting

Sebelum menjalankan aplikasi, perhatikan hal berikut:

- Tutup atau stop MySQL terlebih dahulu.
- Jangan menjalankan aplikasi saat `mysqld.exe` masih aktif.
- Jangan hapus folder `data` secara manual sebelum proses selesai.
- Jangan mematikan komputer ketika proses copy sedang berjalan.
- Pastikan storage masih cukup untuk membuat salinan data.
- Untuk database yang sangat besar, proses copy bisa memakan waktu lebih lama.

---

## Apakah Data Aman?

Aplikasi ini dibuat untuk mengurangi risiko kesalahan manual, tetapi tetap disarankan melakukan backup tambahan sebelum menjalankan perbaikan, terutama jika database sangat penting.

Minimal, salin dulu folder berikut ke lokasi lain:

```text
xampp/mysql/data
```

Contoh backup manual:

```text
D:\backup_mysql_xampp\data_backup
```

---

## Batasan Aplikasi

FixXampp tidak selalu bisa memperbaiki semua jenis error MySQL.

Aplikasi ini lebih cocok untuk error yang berkaitan dengan folder `data` MySQL XAMPP. Jika penyebab error adalah hal lain, aplikasi ini mungkin tidak menyelesaikan masalah.

Contoh penyebab lain:

- Port MySQL bentrok dengan aplikasi lain.
- Service MySQL lain sedang berjalan.
- File database benar-benar rusak parah.
- Permission folder XAMPP bermasalah.
- Antivirus memblokir file MySQL.
- Konfigurasi `my.ini` bermasalah.

---

## Troubleshooting

### MySQL Masih Tidak Bisa Start

Coba cek beberapa hal berikut:

1. Buka XAMPP Control Panel.
2. Klik tombol **Logs** pada bagian MySQL.
3. Buka file log MySQL.
4. Cek apakah ada pesan error baru.
5. Pastikan tidak ada service MySQL/MariaDB lain yang memakai port `3306`.

Untuk mengecek port di Windows, bisa gunakan:

```bash
netstat -ano | findstr :3306
```

Jika port `3306` sedang dipakai aplikasi lain, ubah port MySQL atau hentikan aplikasi yang menggunakan port tersebut.

---

### Aplikasi Tidak Bisa Menulis ke Folder XAMPP

Coba jalankan aplikasi dengan klik kanan:

```text
Run as administrator
```

Masalah ini biasanya terjadi jika XAMPP berada di folder yang membutuhkan izin akses lebih tinggi.

---

### Folder Backup Tidak Ada

Jika folder berikut tidak ditemukan:

```text
xampp/mysql/backup
```

maka aplikasi tidak bisa menjalankan proses perbaikan, karena folder `backup` adalah sumber data MySQL bawaan yang digunakan untuk membuat ulang folder `data`.

---

## Alur Manual yang Diotomatisasi

Aplikasi ini pada dasarnya mengotomatisasi langkah manual berikut:

1. Masuk ke folder:

   ```text
   xampp/mysql
   ```

2. Copy atau rename folder:

   ```text
   data
   ```

   menjadi folder backup lama, misalnya:

   ```text
   data_old
   ```

3. Copy folder:

   ```text
   backup
   ```

   menjadi:

   ```text
   data
   ```

4. Copy semua folder database dari `data_old` ke `data`, kecuali:

   ```text
   test
   phpmyadmin
   mysql
   performance_schema
   ```

5. Copy file:

   ```text
   data_old/ibdata1
   ```

   ke:

   ```text
   data/ibdata1
   ```

   dan timpa file `ibdata1` yang baru.

---

## Saran Penggunaan

Gunakan aplikasi ini sebagai alat bantu perbaikan cepat untuk XAMPP lokal, terutama pada environment development.

Tidak disarankan menjalankan aplikasi ini pada server production tanpa backup penuh dan pemeriksaan manual terlebih dahulu.

---

## Kontribusi

Pull request, issue, dan saran perbaikan sangat diterima.

Repository:

```text
https://github.com/zeppyx13/XAMPP-Fixer.git
```

---

## Disclaimer

Gunakan aplikasi ini dengan risiko masing-masing.

Walaupun aplikasi ini dibuat untuk membantu mengurangi kesalahan manual, selalu lakukan backup data penting sebelum melakukan proses perbaikan database.
