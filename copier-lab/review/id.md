# Penyalin transaksi MT5 · Bahasa Indonesia

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-id.apkg) · [PDF](../handouts/mt5-copier-id.pdf)

Gunakan akun demo saja. Layanan cloud dapat dikenakan biaya.

<details>
<summary>1. Akun mana yang mengirim transaksi asli?</summary>

Akun master mengirim transaksi dan akun pengikut menerima salinannya.

[Tonton dalam bahasa Indonesia · 0:12](https://mrpc.pro/tutorials/console/copier-gui?lang=id&t=12&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=id_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. Apakah lot tetap berubah mengikuti volume master?</summary>

Tidak. Setiap salinan meminta volume yang sudah ditetapkan. Batas broker tetap berlaku.

[Tonton dalam bahasa Indonesia · 1:19](https://mrpc.pro/tutorials/console/copier-gui?lang=id&t=79&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=id_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. Apa arti kesalahan MT5 10019?</summary>

Dana tidak cukup untuk transaksi tersebut. Periksa margin bebas pengikut dan volume yang diminta. TRADE_RETCODE_NO_MONEY

[Tonton dalam bahasa Indonesia · 1:59](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=id&t=119&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=id_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. Berapa kali lipat volume yang diminta pengikut dibandingkan transaksi master?  (0,01 → 100)</summary>

100 ÷ 0,01 = 10 000 ×  Broker menolak permintaan itu. Posisi 100 lot tidak terbuka di akun pengikut.

[Tonton dalam bahasa Indonesia · 2:26](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=id&t=146&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=id_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. Apakah menyimpan lot tetap baru otomatis mengulang order yang gagal?</summary>

Jangan menganggap demikian. Periksa posisi terbuka dan uji dengan order demo baru yang tiketnya berbeda.

[Tonton dalam bahasa Indonesia · 5:37](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=id&t=337&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=id_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. Apakah nomor tiket kedua akun harus sama?</summary>

Tidak. Cari catatan yang ditautkan lalu cocokkan simbol, arah dan volume yang dieksekusi.

[Tonton dalam bahasa Indonesia · 6:05](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=id&t=365&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=id_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. Bisakah posisi pengikut tetap terbuka setelah master menutup posisi?</summary>

Ya. Jika Strict close aktif, penutupan posisi master saja tidak menutup salinannya.

[Tonton dalam bahasa Indonesia · 3:34](https://mrpc.pro/tutorials/console/copier-gui?lang=id&t=214&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=id_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. Bagaimana cara memastikan salinan sudah ditutup?</summary>

Periksa kedua akun, segarkan hasil dan buka detail transaksi terkait dalam daftar transaksi tertutup.

[Tonton dalam bahasa Indonesia · 7:55](https://mrpc.pro/tutorials/console/copier-gui?lang=id&t=475&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=id_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[Uji penyalinan di dua akun demo](../mt5-error-10019.md#id) · [Jupyter](../mt4-mt5-lots-id.ipynb)
