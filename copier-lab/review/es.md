# Copiador de operaciones MT5 · Español

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-es.apkg) · [PDF](../handouts/mt5-copier-es.pdf)

Solo con cuentas demo. El servicio en la nube puede tener coste.

<details>
<summary>1. ¿Qué cuenta envía la operación original?</summary>

La cuenta maestra la envía y la seguidora recibe la copia.

[Ver en español · 0:12](https://mrpc.pro/tutorials/console/copier-gui?lang=es&t=12&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=es_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. ¿El lote fijo aumenta con el volumen de la maestra?</summary>

No. Se solicita el volumen configurado para cada copia. Se aplican los límites del bróker.

[Ver en español · 1:25](https://mrpc.pro/tutorials/console/copier-gui?lang=es&t=85&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=es_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. ¿Qué significa el error 10019 de MT5?</summary>

Faltan fondos para la operación. Revisa el margen disponible de la seguidora y el volumen solicitado. TRADE_RETCODE_NO_MONEY

[Ver en español · 2:14](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&t=134&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=es_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. ¿Cuántas veces mayor fue el volumen solicitado en la seguidora?  (0,01 → 100)</summary>

100 ÷ 0,01 = 10 000 ×  El bróker rechazó la solicitud. No se abrió una posición de 100 lotes.

[Ver en español · 2:44](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&t=164&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=es_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. ¿Al guardar un lote fijo nuevo se reintenta la operación fallida?</summary>

No lo des por hecho. Revisa las posiciones abiertas y prueba con otra orden demo y un ticket nuevo.

[Ver en español · 6:18](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&t=378&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=es_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. ¿Deben coincidir los tickets de ambas cuentas?</summary>

No. Busca los registros vinculados y compara símbolo, dirección y volumen ejecutado.

[Ver en español · 6:47](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&t=407&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=es_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. ¿Puede quedar abierta la copia cuando cierra la maestra?</summary>

Sí. Con Strict close activado, el cierre de la maestra por sí solo no cierra la copia.

[Ver en español · 4:03](https://mrpc.pro/tutorials/console/copier-gui?lang=es&t=243&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=es_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. ¿Cómo se comprueba el cierre de la copia?</summary>

Revisa ambas cuentas, actualiza los resultados y abre la operación vinculada en la lista de cerradas.

[Ver en español · 9:04](https://mrpc.pro/tutorials/console/copier-gui?lang=es&t=544&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=es_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[Prueba la copia entre dos cuentas demo](../mt5-error-10019.md#es) · [Jupyter](../mt4-mt5-lots-es.ipynb)
