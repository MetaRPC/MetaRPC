# MT5 işlem kopyalayıcı · Türkçe

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-tr.apkg) · [PDF](../handouts/mt5-copier-tr.pdf)

Yalnızca demo hesapları kullanın. Bulut hizmetleri ücretli olabilir.

<details>
<summary>1. İlk işlemi hangi hesap gönderir?</summary>

Ana hesap işlemi gönderir, takipçi hesap kopyayı alır.

[Türkçe izle · 0:12](https://mrpc.pro/tutorials/console/copier-gui?lang=tr&t=12&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=tr_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. Sabit lot ana hesabın hacmine göre değişir mi?</summary>

Hayır. Her kopya için ayarlanan hacim istenir. Aracı kurumun sınırları geçerlidir.

[Türkçe izle · 1:19](https://mrpc.pro/tutorials/console/copier-gui?lang=tr&t=79&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=tr_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. MT5 hata kodu 10019 ne anlama gelir?</summary>

İşlem için yeterli kaynak yoktur. Takipçinin serbest teminatını ve istenen hacmi kontrol edin. TRADE_RETCODE_NO_MONEY

[Türkçe izle · 2:03](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=tr&t=123&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=tr_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. Takipçide istenen hacim ana işlem hacminin kaç katıydı?  (0,01 → 100)</summary>

100 ÷ 0,01 = 10 000 ×  Aracı kurum talebi reddetti. Takipçide 100 lotluk pozisyon açılmadı.

[Türkçe izle · 2:31](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=tr&t=151&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=tr_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. Sabit lotu değiştirmek başarısız emri otomatik olarak tekrarlar mı?</summary>

Bunu varsaymayın. Açık pozisyonları kontrol edin ve farklı numaralı yeni bir demo emriyle deneyin.

[Türkçe izle · 5:47](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=tr&t=347&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=tr_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. İki hesabın işlem numarası aynı mı olmalı?</summary>

Hayır. Bağlantılı kayıtları bulup sembolü, yönü ve gerçekleşen hacmi karşılaştırın.

[Türkçe izle · 6:11](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=tr&t=371&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=tr_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. Ana pozisyon kapanınca takipçi pozisyonu açık kalabilir mi?</summary>

Evet. Strict close açıksa ana pozisyonun kapanması tek başına kopyayı kapatmaz.

[Türkçe izle · 3:30](https://mrpc.pro/tutorials/console/copier-gui?lang=tr&t=210&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=tr_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. Kopyanın kapandığını nasıl doğrularsınız?</summary>

İki hesabı kontrol edin, sonuçları yenileyin ve kapanan işlemler arasındaki bağlantılı kaydı açın.

[Türkçe izle · 7:44](https://mrpc.pro/tutorials/console/copier-gui?lang=tr&t=464&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=tr_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[İki demo hesapla kopyalamayı test edin](../mt5-error-10019.md#tr) · [Jupyter](../mt4-mt5-lots-tr.ipynb)
