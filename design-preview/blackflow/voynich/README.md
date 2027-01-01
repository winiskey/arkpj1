# 荆楚歌 · 伏尼契手稿星轨试排

在预览服务中打开 `/voynich/`。使用离线包时，先完整解压，再打开根目录的 `index.html`。这份校样独立于第三届主原型与第二届正式站。

## 试排方法

1. 在封面底部切换三种字形。默认让 Voynich 123 沿金色星轨排列，中央的英文标题保留 Blackflow Folia。勾选「同时替换英文标题」可以查看全符号效果。
2. 打开「查看字样」，输入 `Jingchu Song` 或 `The Blackflow`，对照同一串字符在各款字体中的形状。「手稿开篇」载入有出处的转写样例。「还原」恢复英文题名。
3. 点击「试用本地字体」，选择可获准试用的单个 TTF、OTF、WOFF 或 WOFF2 文件，大小上限为 20 MiB。若拿到的是 ZIP，请先解压。用「看封面」检查曲线排列，或用「移除」清空本地字样。文件仅在该页内存中使用，刷新后失效。页面不上传、不安装、不转换文件。

## 字体来源与使用范围

| 字体 | 来源与版本 | 试排用途 |
| --- | --- | --- |
| Blackflow Folia | 项目手绘英文，1.000。使用封面花体 `ss01` | 可读英文题名和题签 |
| Jingchu Seal | 项目 SVG「荆楚歌贰」的四字轮廓。此页只排「荆楚歌」 | 中文字标 |
| Voynich 123 | [Font Library](https://fontlibrary.org/en/font/voynich)，内部版本 1.23。Glenn Claston 创作，William Porquet 修订。字体版权字段标注为公有领域 | 手写感较强的星轨与页边批注 |
| Fairfax V101 HD | [Kreative Software 原始 TTF](https://github.com/kreativekorp/voynich-unicode/tree/481434bb3be79783a20c2d66a1648bdf9fa0866f/Fairfax)，2019.06.24。保留 [SIL OFL 1.1 全文](./OFL.txt) | 细线符号和对照样本 |

随包保留 Fairfax 的原始 TTF 和授权文件。再分发请同时保留版权与许可声明，留意保留字体名称的条款。

### MaisFontes 上的 Voynich

[MaisFontes 试排页](https://hk.maisfontes.com/voynich-1.font)收录的是 Rob Barba 为 Megami Studios 设计的 Voynich Regular，页面列出 2009 年的 1.00 版。点「产生」可查看效果、下载字样图片。该页说明字体下载包提供 OTF 或 TTF，未见直接导出 WOFF2 的选项。

[Megami Studios 发布的 Voynich Font Pack](https://megami-studios.itch.io/voynich-font-pack)是付费字体包，列有 WOFF、WOFF2、OTF 和 TTF。[MyFonts 的同名字体页面](https://www.myfonts.com/collections/voynich-font-megami-studios)单列 Webfonts 授权。各渠道的版本和条款可能不同，公开嵌入前应以取得文件时适用的许可为准。本页和离线包均未收录 Rob Barba 的字体或生成的图片。

## 星轨文本

内置的两款 V101 字体按键位显示手稿符号。给英文换字体只会替换字形，不会翻译语义。星轨使用 [Glenn Claston 的 V101 转写](https://www.voynich.nu/data/GC2a-n.txt)中的四段行首，分隔点换为空格，首行的 `9,hae` 合排为 `9hae`。窄屏保留右上和左下两段。普通英文和临时导入的字体沿用英文题字，避免假设外部字体使用 V101 编码。

| 位置 | 抄本叶号与行号 | 输入 |
| --- | --- | --- |
| 左上 | f67r1.6 | `8az ae 1coe 8ae` |
| 右上 | f1r.1 | `fa19s 9hae ay Akam` |
| 左下 | f86v3.1 | `k1c89 4ohcc89 4oc79` |
| 右下 | f68r1.1 | `2oh19 1kcc9 1okcc9` |

网页中应保留可读的赛事名称、导航和赛程。星轨均作为装饰处理，屏幕阅读器会跳过这些符号。

## 网页文件

将 `faces.css`、`Voynich123.woff2`、`FairfaxV101HD.ttf` 和 `OFL.txt` 放在同一目录。选择 `font-family: "Voynich 123", serif` 或 `font-family: "Fairfax V101 HD", serif`。这些样式只应用于手稿注记，部分大写字母、数字和标点没有对应字形。

Voynich 123 的原 TTF 来自 [Font Library 的样式表](https://fontlibrary.org/face/voynich)，原文件 SHA-256 为 `39ba7b1e40d38031d155bc957994a07036e735106abff4495a7d4b80104d2962`。使用 FontTools 和 Brotli 将容器转换为 WOFF2，保留 183 个 Unicode 映射、186 个字形的轮廓和字宽。
