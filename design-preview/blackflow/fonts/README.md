# 荆楚歌 · 网络字体与桌面字体

打开同目录的 `index.html` 即可查看原稿对照，试写英文、开关连字和花体。网站直接使用两个 WOFF2 文件，无需安装字体。字体包里的 `desktop/` 另有供设计软件使用的 OTF 文件。

离线 ZIP 中的样张把两套字体内嵌到 HTML 中，便于解压后本地预览。接入网站时使用下方的独立样式表与 WOFF2 文件，让不同页面复用浏览器缓存。

## 直接使用

手稿装饰另用 `voynich/faces.css`。星轨、页边题花和转场装饰使用 Voynich 123，植物细注使用 Fairfax V101 HD。两者需要 V101 键位输入，使用时把装饰标为 `aria-hidden="true"`，保留可读的赛事名称、栏目和学名。原型中 `voynich/` 与 `fonts/` 同级，独立字体包中 `voynich/` 位于包的根目录，内含字体来源说明和 Fairfax 的 OFL 授权全文。

将 `type.css` 和两个 `.woff2` 放在同一目录。例如将它们放进站点的 `fonts/` 目录，在页面引用下列样式。

```html
<link rel="stylesheet" href="fonts/type.css">

<!-- 三个原字，届次由外面的正文单独排版 -->
<h1 class="jingchu">荆楚歌</h1>
<span>第三届</span>

<!-- 连续四字自动组合成原始字标 -->
<span class="jingchu-mark">荆楚歌贰</span>

<!-- 英文常规字形和封面花体 -->
<span class="folia" lang="en">Field Manual</span>
<span class="folia folia-initials" lang="en">Jingchu Song</span>
```

给字标单独设置 `font-size` 即可调整大小。整幅字标的高度为 1em，宽高比为 166∶70。保留 `.jingchu-mark` 的宽高、溢出裁切、零缩进和标准字距，以对应 SVG 原始画框。不要额外加粗或横向拉伸。其余中文沿用页面正文样式。

## 中文 · Jingchu Seal

字形来自项目 `public/title-bitmap.svg`，包内的同名文件是原图副本。四个汉字直接对应 Unicode。原稿左侧的塔形标志和中间的纹样分别保留，可单独调用。

| 输入 | 效果 |
| --- | --- |
| 荆、楚、歌、贰 | 四个独立字形 |
| 荆楚歌贰，启用 `liga` | 原画框内的完整组合字标 |
| U+E000 | 塔形标志 |
| U+00B7 · | 分隔纹样 |
| U+E001 | 完整字标，适合不自动启用中文连字的应用 |

网页优先用可选择、可搜索的「荆楚歌贰」。设计软件若未自动合字，开启标准连字，或从字形面板选择 U+E001。需要无裁切的拆分元素时，可按塔、荆、楚、歌、分隔、贰的顺序排列。

Canvas 绘制原图时可直接使用 U+E001。下例的画布尺寸为 1660 × 700，基线位置与原图相同。

```js
await document.fonts.load('700px "Jingchu Seal"', "\uE001");
const canvas = document.querySelector("canvas");
canvas.width = 1660;
canvas.height = 700;
const context = canvas.getContext("2d");
context.font = '700px "Jingchu Seal"';
context.fillText("\uE001", 0, 620);
```

## 英文 · Blackflow Folia

以伏尼契手稿中低矮的字腹、重复的弧线和回环长竖为设计线索，重新绘制可读的拉丁字母。使用常规字母输入，覆盖 A–Z、a–z、0–9、可打印 ASCII 标点与常用引号、破折号等。适合标题、题签和注释，正文建议继续使用原有正文字体。

- `liga` 提供 th、tt、ff、fi、fl 五组连写。
- `ss01` 提供 J、S、g 三个花体变体，适合封面和大字号题字。
- `kern` 提供字偶间距调整。要使用连写，请保留默认字距。

本套英文字体没有完整的重音拉丁字母、希腊字母和西里尔字母。未收录的文字由系统字体回退。
