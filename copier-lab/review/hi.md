# MT5 ट्रेड कॉपियर · हिन्दी

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-hi.apkg) · [PDF](../handouts/mt5-copier-hi.pdf)

केवल डेमो खातों का उपयोग करें। क्लाउड सेवा का शुल्क लग सकता है।

<details>
<summary>1. मूल ट्रेड किस खाते से आता है?</summary>

मास्टर खाता ट्रेड भेजता है और फ़ॉलोअर खाते में उसकी कॉपी आती है।

[हिन्दी में देखें · 0:14](https://mrpc.pro/tutorials/console/copier-gui?lang=hi&t=14&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=hi_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. क्या तय लॉट मास्टर के वॉल्यूम के साथ बदलता है?</summary>

नहीं। हर कॉपी के लिए तय मात्रा का अनुरोध होता है। ब्रोकर की सीमाएँ लागू रहती हैं।

[हिन्दी में देखें · 1:21](https://mrpc.pro/tutorials/console/copier-gui?lang=hi&t=81&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=hi_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. MT5 की त्रुटि 10019 का क्या अर्थ है?</summary>

ट्रेड के लिए पर्याप्त धन नहीं है। फ़ॉलोअर का उपलब्ध मार्जिन और माँगी गई मात्रा जाँचें। TRADE_RETCODE_NO_MONEY

[हिन्दी में देखें · 2:07](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=hi&t=127&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=hi_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. फ़ॉलोअर के लिए माँगी गई मात्रा मूल ट्रेड की कितनी गुना थी?  (0.01 → 100)</summary>

100 ÷ 0.01 = 10 000 ×  ब्रोकर ने अनुरोध अस्वीकार कर दिया। फ़ॉलोअर में 100 लॉट की पोज़िशन नहीं खुली।

[हिन्दी में देखें · 2:33](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=hi&t=153&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=hi_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. क्या तय लॉट बदलने पर विफल ऑर्डर अपने आप दोबारा जाता है?</summary>

ऐसा मानकर न चलें। खुली पोज़िशन जाँचें और अलग टिकट वाले नए डेमो ऑर्डर से परीक्षण करें।

[हिन्दी में देखें · 5:43](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=hi&t=343&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=hi_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. क्या दोनों खातों के टिकट नंबर एक होने चाहिए?</summary>

नहीं। जुड़े हुए रिकॉर्ड में सिंबल, दिशा और निष्पादित मात्रा जाँचें।

[हिन्दी में देखें · 6:09](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=hi&t=369&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=hi_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. क्या मास्टर के बंद होने पर भी फ़ॉलोअर की पोज़िशन खुली रह सकती है?</summary>

हाँ। Strict close चालू होने पर केवल मास्टर की पोज़िशन बंद करने से कॉपी बंद नहीं होती।

[हिन्दी में देखें · 3:38](https://mrpc.pro/tutorials/console/copier-gui?lang=hi&t=218&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=hi_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. कॉपी बंद होने की पुष्टि कैसे करें?</summary>

दोनों खाते जाँचें। परिणाम रीफ़्रेश करें और बंद ट्रेड की सूची में जुड़ा रिकॉर्ड खोलें।

[हिन्दी में देखें · 7:51](https://mrpc.pro/tutorials/console/copier-gui?lang=hi&t=471&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=hi_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[दो डेमो खातों पर कॉपी की जाँच करें](../mt5-error-10019.md#hi) · [Jupyter](../mt4-mt5-lots-hi.ipynb)
