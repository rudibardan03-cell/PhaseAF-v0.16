# PhaseAF v0.16 — perubahan

## Perbaikan
- Sample rate dari pilihan aplikasi sekarang diteruskan ke plugin AudioRecord, bukan dipatok 48 kHz.
- Jika plugin native gagal, aplikasi tidak lagi diam-diam berpindah ke input browser yang bisa mono.
- Mode referensi Loopback memerlukan minimal 2 kanal input; koneksi mono ditolak agar hasil TF tidak salah dibaca.
- Coherence per pita dihitung dari agregat Gxy, Gxx, dan Gyy, bukan rata-rata coherence tiap bin.
- STOP/DISCONNECT menghentikan sumber generator, melepas node, menutup AudioContext milik generator, dan membersihkan audio capture.
- Sweep menjadi one-shot, bukan berulang dengan jeda kosong.
- Plugin memeriksa ID perangkat yang dipilih dan mengembalikan informasi diagnostik routing capture.
- Versi package, label UI, workflow, dan panduan diselaraskan ke v0.16.

## Batasan yang belum diselesaikan pada v0.16
- Output generator masih mengikuti rute default Android/WebView; pemilihan output USB 1/2 secara native belum diimplementasikan.

## Belum dapat dijamin tanpa pengujian perangkat
- Routing output generator ke USB Output 1/2 secara eksplisit.
- Kecocokan kanal L/R pada seluruh kombinasi Android dan USB interface.
- Latensi, drift clock, polaritas, dan delay akustik pada hardware fisik.
- Build APK aktual melalui GitHub Actions.
