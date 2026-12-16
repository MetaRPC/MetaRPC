# Copieur de trades MT5 · Français

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-fr.apkg) · [PDF](../handouts/mt5-copier-fr.pdf)

Comptes démo uniquement. Des frais de service cloud peuvent s’appliquer.

<details>
<summary>1. Quel compte envoie l’ordre initial ?</summary>

Le compte maître envoie l’ordre. Le compte suiveur reçoit la copie.

[Voir en français · 0:12](https://mrpc.pro/tutorials/console/copier-gui?lang=fr&t=12&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=fr_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. Le lot fixe varie-t-il selon le volume du maître ?</summary>

Non. Le copieur demande le volume configuré pour chaque copie. Les limites du courtier s’appliquent.

[Voir en français · 1:23](https://mrpc.pro/tutorials/console/copier-gui?lang=fr&t=83&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=fr_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. Que signifie l’erreur MT5 10019 ?</summary>

Les fonds sont insuffisants. Vérifiez la marge disponible du suiveur et le volume demandé. TRADE_RETCODE_NO_MONEY

[Voir en français · 1:52](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=fr&t=112&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=fr_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. Par combien le volume demandé au suiveur a-t-il été multiplié ?  (0,01 → 100)</summary>

100 ÷ 0,01 = 10 000 ×  Le courtier a refusé la demande. Aucune position de 100 lots ne s’est ouverte sur le compte suiveur.

[Voir en français · 2:19](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=fr&t=139&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=fr_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. Modifier le lot fixe relance-t-il l’ordre refusé ?</summary>

Ne le supposez pas. Vérifiez les positions ouvertes et testez un nouvel ordre de démonstration avec un autre ticket.

[Voir en français · 5:22](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=fr&t=322&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=fr_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. Les tickets des deux comptes doivent-ils être identiques ?</summary>

Non. Retrouvez les enregistrements liés et vérifiez le symbole, le sens et le volume exécuté.

[Voir en français · 5:52](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=fr&t=352&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=fr_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. Le suiveur peut-il rester ouvert après la clôture du maître ?</summary>

Oui. Si Strict close est activé, la clôture du maître ne suffit pas à fermer la copie.

[Voir en français · 3:47](https://mrpc.pro/tutorials/console/copier-gui?lang=fr&t=227&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=fr_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. Comment confirmer la clôture de la copie ?</summary>

Vérifiez les deux comptes, actualisez les résultats et ouvrez le détail de la transaction liée parmi les opérations clôturées.

[Voir en français · 8:20](https://mrpc.pro/tutorials/console/copier-gui?lang=fr&t=500&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=fr_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[Testez la copie sur deux comptes démo](../mt5-error-10019.md#fr) · [Jupyter](../mt4-mt5-lots-fr.ipynb)
