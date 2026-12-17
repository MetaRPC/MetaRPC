# MT4 and MT5 trade copier lot calculator for websites

[Download all 16 languages](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-calculator.zip) or choose a single HTML file below. Open it directly in a modern browser for offline use. To put the calculator on your own website, serve the HTML file from your site's `/widgets/` directory and paste the corresponding iframe into your article. This also works inside a custom HTML block if your editor permits sandboxed iframes.

The English version starts with a master volume of 0.10 lots and a multiplier of 0.5. The follower request is 0.05 lots. Set the step to 0.02 to see a mismatch. Restore 0.01 and raise the minimum to 0.10 to see a different reason the same request fails.

## What this checks

This worksheet applies `LotMultiplier` with contract adjustment off. It multiplies the two positive decimals, checks the follower minimum and maximum, and tests for a multiple of the step from zero. It never rounds a value to pass. The example uses fictional contract limits. It cannot verify margin, instrument equivalence, broker acceptance or execution. Test your own setup with demo accounts.

Use positive values up to 100,000,000 with up to eight decimal places. A single dot or comma means a decimal point. Omit thousands separators. The calculation uses scaled integers and keeps the full product. No sign-in, API key, broker connection, third-party scripts or cookies are required.

## Publishing notes

- Host the HTML file on your own site. GitHub raw URLs are downloads. Keep iframe scrolling available on narrow screens and for readers who zoom in.
- The calculation runs in the reader’s browser. The file loads no remote assets. Two optional links open the full MetaRPC calculator and the troubleshooting video in the selected language. Only fixed campaign and language labels are included. Input values stay inside the frame.
- The sandbox allows the calculation script and reader-initiated links. The iframe has no same-origin access to its parent. If your site blocks inline scripts, check its content policy before embedding. Avoid weakening site-wide settings.
- Check your copy by comparing its SHA-256 digest with [the list of checksums](SHA256SUMS.txt). Keep the file intact. HTML optimizers may change the script and break its integrity check.

## Choose a language

| Language | Standalone file | Embed snippet |
|---|---|---|
| English | [Download copier-en.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-en.html) | [HTML](#en) |
| Español | [Download copier-es.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-es.html) | [HTML](#es) |
| Português | [Download copier-pt.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-pt.html) | [HTML](#pt) |
| Français | [Download copier-fr.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-fr.html) | [HTML](#fr) |
| Русский | [Download copier-ru.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-ru.html) | [HTML](#ru) |
| 中文 | [Download copier-zh.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-zh.html) | [HTML](#zh) |
| 日本語 | [Download copier-ja.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-ja.html) | [HTML](#ja) |
| 한국어 | [Download copier-ko.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-ko.html) | [HTML](#ko) |
| العربية | [Download copier-ar.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-ar.html) | [HTML](#ar) |
| हिन्दी | [Download copier-hi.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-hi.html) | [HTML](#hi) |
| বাংলা | [Download copier-bn.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-bn.html) | [HTML](#bn) |
| اردو | [Download copier-ur.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-ur.html) | [HTML](#ur) |
| Türkçe | [Download copier-tr.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-tr.html) | [HTML](#tr) |
| ไทย | [Download copier-th.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-th.html) | [HTML](#th) |
| Bahasa Indonesia | [Download copier-id.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-id.html) | [HTML](#id) |
| Tiếng Việt | [Download copier-vi.html](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/widget/copier-vi.html) | [HTML](#vi) |

<a id="en"></a>
### English

```html
<iframe src="/widgets/copier-en.html" title="Trade copier lot-sizing calculator" lang="en"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="es"></a>
### Español

```html
<iframe src="/widgets/copier-es.html" title="Calculadora de lotes para copiadores de operaciones" lang="es"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="pt"></a>
### Português

```html
<iframe src="/widgets/copier-pt.html" title="Calculadora de lotes para copiadores de operações" lang="pt"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="fr"></a>
### Français

```html
<iframe src="/widgets/copier-fr.html" title="Calculateur de lots pour copieur de trades" lang="fr"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="ru"></a>
### Русский

```html
<iframe src="/widgets/copier-ru.html" title="Калькулятор лотов для копирования сделок" lang="ru"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="zh"></a>
### 中文

```html
<iframe src="/widgets/copier-zh.html" title="交易复制器手数计算器" lang="zh"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="ja"></a>
### 日本語

```html
<iframe src="/widgets/copier-ja.html" title="取引コピーのロット計算ツール" lang="ja"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="ko"></a>
### 한국어

```html
<iframe src="/widgets/copier-ko.html" title="거래 복사기 랏 계산기" lang="ko"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="ar"></a>
### العربية

```html
<iframe src="/widgets/copier-ar.html" title="حاسبة حجم اللوت لناسخ الصفقات" lang="ar"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="hi"></a>
### हिन्दी

```html
<iframe src="/widgets/copier-hi.html" title="ट्रेड कॉपियर लॉट कैलकुलेटर" lang="hi"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="bn"></a>
### বাংলা

```html
<iframe src="/widgets/copier-bn.html" title="ট্রেড কপিয়ার লট ক্যালকুলেটর" lang="bn"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="ur"></a>
### اردو

```html
<iframe src="/widgets/copier-ur.html" title="ٹریڈ کاپیئر لاٹ کیلکولیٹر" lang="ur"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="tr"></a>
### Türkçe

```html
<iframe src="/widgets/copier-tr.html" title="İşlem kopyalayıcı lot hesaplayıcısı" lang="tr"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="th"></a>
### ไทย

```html
<iframe src="/widgets/copier-th.html" title="เครื่องคำนวณล็อตสำหรับตัวคัดลอกการซื้อขาย" lang="th"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="id"></a>
### Bahasa Indonesia

```html
<iframe src="/widgets/copier-id.html" title="Kalkulator ukuran lot penyalin transaksi" lang="id"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```

<a id="vi"></a>
### Tiếng Việt

```html
<iframe src="/widgets/copier-vi.html" title="Công cụ tính lot cho bộ sao chép giao dịch" lang="vi"
  loading="lazy" width="560" height="760" style="border:0;max-width:100%"
  sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer"></iframe>
```
