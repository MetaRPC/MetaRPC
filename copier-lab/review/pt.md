# Copiador de operações MT5 · Português

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-pt.apkg) · [PDF](../handouts/mt5-copier-pt.pdf)

Use apenas contas demo. O serviço em nuvem pode gerar custos.

<details>
<summary>1. Qual conta envia a operação original?</summary>

A conta principal envia a operação e a seguidora recebe a cópia.

[Assistir em português · 0:12](https://mrpc.pro/tutorials/console/copier-gui?lang=pt&t=12&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=pt_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. O lote fixo varia com o volume da conta principal?</summary>

Não. Cada cópia solicita o volume configurado. Os limites da corretora continuam valendo.

[Assistir em português · 1:24](https://mrpc.pro/tutorials/console/copier-gui?lang=pt&t=84&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=pt_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. O que significa o erro 10019 no MT5?</summary>

Saldo ou margem insuficiente para essa operação. Confira a margem disponível na seguidora e o volume solicitado. TRADE_RETCODE_NO_MONEY

[Assistir em português · 2:12](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&t=132&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=pt_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. Quantas vezes o volume solicitado na seguidora superou o da conta principal?  (0,01 → 100)</summary>

100 ÷ 0,01 = 10 000 ×  A corretora recusou a solicitação. A seguidora não abriu uma posição de 100 lotes.

[Assistir em português · 2:41](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&t=161&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=pt_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. Salvar outro lote fixo repete a operação que falhou?</summary>

Não conte com isso. Confira as posições abertas e use uma nova ordem demo com outro ticket.

[Assistir em português · 6:12](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&t=372&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=pt_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. Os tickets das duas contas precisam ser iguais?</summary>

Não. Localize os registros vinculados e confira o símbolo, a direção e o volume executado.

[Assistir em português · 6:40](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&t=400&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=pt_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. A cópia pode ficar aberta após o fechamento da posição principal?</summary>

Sim. Com Strict close ativo, o fechamento da posição principal por si só não encerra a cópia.

[Assistir em português · 3:50](https://mrpc.pro/tutorials/console/copier-gui?lang=pt&t=230&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=pt_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. Como confirmar o fechamento da cópia?</summary>

Confira as duas contas, atualize os resultados e abra o registro vinculado nas operações encerradas.

[Assistir em português · 8:31](https://mrpc.pro/tutorials/console/copier-gui?lang=pt&t=511&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=pt_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[Teste a cópia em duas contas demo](../mt5-error-10019.md#pt) · [Jupyter](../mt4-mt5-lots-pt.ipynb)
