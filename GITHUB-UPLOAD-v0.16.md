# Petunjuk upload GitHub — PhaseAF v0.16

1. Buat branch baru `phaseaf-v0.16` atau repositori baru agar v0.15 tetap aman.
2. Upload seluruh isi folder proyek `PhaseAF-APK` ke root repositori (jangan upload folder pembungkus ZIP di luarnya).
3. Pastikan `.github/workflows/build-apk.yml` ikut terunggah.
4. Commit dan push ke branch `main`/`master`, atau jalankan workflow secara manual dari tab Actions.
5. Buka Actions → Build PhaseAF v0.16 APK → tunggu sampai hijau.
6. Unduh artifact `PhaseAF-v0.16-debug-apk`, ekstrak, lalu instal `app-debug.apk`.

## File yang wajib di-upload
- `www/index.html`
- `www/usb-stereo-shim.js`
- `ci/android/MainActivity.java`
- `ci/android/UsbStereoPlugin.java`
- `ci/prepare_www.py`
- `ci/patch_android.py`
- `.github/workflows/build-apk.yml`
- `package.json`
- `capacitor.config.json`
- `PANDUAN.md`
- `.gitignore`

`CHANGELOG-v0.16.md` dan `GITHUB-UPLOAD-v0.16.md` juga disarankan di-upload sebagai dokumentasi.

## Jangan upload
- Folder `android/` hasil build lokal (workflow membuatnya sendiri).
- `node_modules/`, `.gradle/`, file APK hasil build lama, cache, atau folder `build/`.
- File kalibrasi pribadi atau rekaman pengukuran kecuali memang ingin dibagikan.

## Catatan penting
Output generator pada v0.16 masih mengikuti rute default Android. Sebelum tes akustik, verifikasi dengan meter/interface bahwa sinyal benar-benar keluar pada output USB yang dimaksud. Jangan menganggap Output 1/2 sudah terkunci secara software.

## Uji wajib setelah APK terpasang
- Setup: pilih USB interface, pilih 48 kHz dan 44,1 kHz secara bergantian, cek kanal yang terdeteksi.
- Mode Loopback: pastikan koneksi mono ditolak, bukan dipakai diam-diam.
- Generator: uji Left, Right, dan L+R; pastikan STOP dan DISCONNECT benar-benar menghentikan suara.
- Uji delay/TF dengan loopback kabel, lalu pengukuran akustik ECM8000.
- Ekspor trace dan periksa file TXT/JSON.
