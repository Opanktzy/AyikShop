# Ayik Shop

Offline-first Flutter POS, katalog, inventaris dan pembukuan untuk Android. Versi pengembangan terbaru: **0.5.0**.

## Build APK Android v0.5.0

Workflow GitHub Actions membangun APK release ketika overlay versi baru diunggah ke root repository.

1. Simpan `ayik_shop_app_v0.1.0_source.zip` di root repository.
2. Simpan `ayik_shop_v0.2.0_overlay.zip`, `ayik_shop_v0.3.0_overlay.zip`, dan `ayik_shop_v0.4.0_overlay.zip` di root repository.
3. Upload `ayik_shop_v0.5.0_overlay.zip` ke root repository menggunakan **Add file → Upload files**.
4. Commit ke branch `main`.
5. Buka tab **Actions** dan pilih build terbaru **Build Ayik Shop Android APK**.
6. Setelah status Success, download artifact `ayik-shop-android-v0.5.0-apk`.
7. Ekstrak ZIP artifact untuk mendapatkan `app-release.apk`.

Workflow memeriksa setiap arsip, membuat platform Android, menerapkan overlay v0.2 sampai v0.5, mengonfigurasi permission kamera/internet dan callback Google OAuth, menyelesaikan dependency, menjalankan Dart formatter/analyzer, Flutter tests, validasi SQLite, validasi RLS/Realtime Supabase, validasi kontrak shift/P&L, lalu membangun APK release.

## Pembaruan v0.5.0

- Perbaikan tampilan dashboard ketika hasil laba atau nilai laporan negatif.
- Katalog menggunakan permukaan terang dan kontras stabil; filter stok tidak lagi menyembunyikan produk ketika tidak ada barang menipis.
- Setiap Owner dan Karyawan menggunakan Gmail/Google masing-masing. Role diperoleh melalui undangan Owner dan ditegakkan oleh Supabase RLS.
- Android Google OAuth callback dikonfigurasi untuk `id.ayikshop://login-callback/`.
- Satu laci kas fisik hanya boleh memiliki satu shift aktif untuk mencegah kas dari beberapa kasir tercampur.
- Owner melihat shift aktif seluruh kasir dan riwayat tersimpan yang dikelompokkan per tanggal. Kasir hanya melihat shift miliknya.
- Snapshot shift menyimpan waktu buka/tutup, durasi, penjualan, HPP, jumlah transaksi, kas ekspektasi, uang fisik, dan selisih.
- Checkout yang berhasil langsung masuk ke laporan laba/rugi. Tutup shift hanya merekonsiliasi kas dan tidak menambahkan omzet kedua kali.
- Owner memantau katalog, penjualan, biaya, anggota, dan shift melalui Supabase Realtime.

## Konfigurasi Supabase dan Google

Lihat `docs/CLOUD_SETUP_0.5.0.md`. Jalankan SQL Editor secara berurutan:

1. `supabase/ayik_shop_cloud.sql`
2. `supabase/ayik_shop_cloud_v0.4.0.sql`
3. `supabase/ayik_shop_cloud_v0.5.0.sql`

Aktifkan Google provider di Supabase Authentication, buat OAuth client sesuai petunjuk Supabase, dan tambahkan redirect `id.ayikshop://login-callback/`. Masukkan Project URL dan publishable/anon key di aplikasi. Jangan pernah memasukkan `service_role` atau secret key ke APK.

## Model operasi online dan batasan

v0.5.0 tetap **single-primary-device POS dengan multi-owner cloud monitoring**. SQLite perangkat POS utama adalah sumber kebenaran checkout dan stok. Pertahankan sesi Google Owner pada perangkat POS utama agar profil kasir lokal/PIN dapat melakukan transaksi dan snapshot toko dikirim ke cloud.

Owner lain login memakai Gmail mereka sendiri dan memantau data secara Realtime. Gmail Karyawan adalah identitas terpisah dengan role `CASHIER`, akses cloud dibatasi untuk membaca katalog. Karyawan menjalankan checkout melalui profil lokal/PIN di perangkat POS utama. Pengaitan otomatis Gmail Karyawan dengan profil PIN lokal belum tersedia; nama kasir pada riwayat shift berasal dari profil lokal.

Jangan lakukan checkout dari beberapa HP sekaligus. Sinkronisasi stok dua arah, konflik transaksi offline multi-device, dan server-authoritative checkout belum tersedia.

Retur/void end-to-end, kasbon/cicilan, pembelian supplier, OCR nota, seluruh multi-satuan/grosir, stock opname, shrinkage/prive, PPOB, konsinyasi, printer thermal, serta encrypted backup/restore belum sepenuhnya aktif. Jangan gunakan modul yang belum selesai untuk transaksi nyata.

Build Success memvalidasi pemeriksaan statis, unit tests yang tersedia, SQLite/SQL contracts, dan kompilasi APK. Ini belum menggantikan uji OAuth dengan project Supabase milik toko, uji kamera/perangkat fisik, dan penerimaan akuntansi operasional.
