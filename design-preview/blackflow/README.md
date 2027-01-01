# 荆楚歌第三届 · 沉沦者的黑流树海

[进入交互原型](./index.html) · [对照原稿与试排英文](./fonts/index.html) · [切换星轨字体](./voynich/index.html) · [手稿字体来源和许可](./voynich/README.md)

这是第三届的独立静态原型。双击 `index.html` 即可预览，使用离线包时请先解压整个目录。原型用地址栏片段切换场景，未连接赛事接口。正式站仍保留第二届页面和数据。

## 字标与字体

- **Jingchu Seal** 只取自[原 SVG](../../public/title-bitmap.svg) 的「荆楚歌贰」四个汉字。封面与营地排「荆楚歌」，届次独立标注。历届回顾中的「荆楚歌贰」通过标准连字显示完整字标，保留原稿的塔形标志、分隔纹样和 166 × 70 画框。其他中文沿用正文样式。
- **Blackflow Folia** 以伏尼契手稿的回环长竖、低矮字腹和弧线为线索，手绘了 52 个英文字母、数字和标点。封面启用 J、S、g 的花体，物件题签、转场英文和植物学名使用常规字形。
- **Voynich 123** 用在金色星轨、转场标题两侧、手稿页的朱红题花。四段星轨文字均取自 V101 转写。**Fairfax V101 HD** 用于植物页的细小注记。手稿字形全部作为装饰，加载失败时隐藏，导航和标题保留可读文字。
- [字体样张](./fonts/index.html) 里可展开「滑动对照原图与字体」，查看原 SVG、完整字标与四个独立字形。下方可输入英文，切换花体、连写和字号。网页加载 WOFF2，桌面排版可用字体包内的 OTF。

## 体验路线

1. 点击「进入树海」。黑日从封面所在位置展开，纸面上的莲花与鹿群引出星空，再过渡到营地。第一次进入播放完整转场，稍后返回使用短转场。点击画面、「跳过」或按 Esc 均可结束转场。
2. 在[营地](./index.html#camp)选择物件。电视机、提灯、书本、怀表、面具和放映机分别对应赛事大厅、公告、手册、赛程、队伍与回顾。也可在右上角打开「赛事索引」。
3. [赛事手册](./index.html#rules)在桌面展示跨页图文，手机竖屏可在正文与植物图谱之间翻页。[历届回顾](./index.html#history)展示第二届字标。
4. Esc 优先关闭索引、收起图谱或结束转场，随后可逐级返回。支持浏览器前进与后退。原型跟随系统的减少动态效果偏好。环境声默认关闭，开启后由 Web Audio 在本地生成风声。

第三届赛程、参赛名单、计分细则和直播地址保留待公布或待接入状态。六个栏目在 `blackflow.js` 的 `entries` 中配置。入口名称、英文和图标来自 `index.html` 的营地链接，索引与内页导航复用这些链接。

| 文件 | 用途 |
| --- | --- |
| `blackflow.css`、`records.css` | 封面、营地、索引、内页和移动端布局 |
| `passage.js` | 首次入场 3.26 秒、进入栏目 1.42 秒、返回 0.54 秒 |
| `atmosphere.js` | 林间粒子、指针照明、视差和风声 |
| `fonts/type.css` | 两套字体的声明、连字与花体样式 |
| `voynich/faces.css`、`voynich/OFL.txt` | 两款手稿字体声明和 Fairfax 的原许可文件 |
| `source/typefoundry.py`、`source/folia.py` | 中文原稿转换、英文笔画与 OpenType 特性 |
| `art/`、`source/` | 页面插画和绘图源文件 |

## 参考与素材

- [黑流树海专题站](https://ak.hypergryph.com/is/blackflowofdrowningseekers)与[美术设计分析](https://www.bilibili.com/video/BV1JvN362EuD/)提供场景与林间物件导航的参考。
- [主视觉参考](https://www.bilibili.com/video/BV1vpN96RENp/)与[设计解析](https://www.bilibili.com/video/BV1wmga6oEXo/)用于研究深蓝版画中的明暗兽影、手稿字形、天体轨道和植物图谱。
- [转场参考](https://www.bilibili.com/video/BV1CDNG6sEFF/)用于研究纸页、剪影和星轨之间的切换节奏。

画面使用项目赛事标志和自行绘制的插画。原型未嵌入参考视频、游戏图像或音乐。后续使用《明日方舟》素材时，统一从工作区独立的 `references/ArknightsGameResource/` 素材库选择并记录出处。

## 重新生成字体和插画

预览无需安装 Python。下面的 PowerShell 命令从 `design-preview/blackflow/` 执行，使用 Python 3.12 和[依赖清单](./source/requirements.txt)。依赖和绘图中间文件写入本地忽略目录 `.checks/`。

```powershell
python -m pip install --target .checks/pydeps -r source/requirements.txt
$env:PYTHONPATH = (Resolve-Path -LiteralPath .checks/pydeps).Path
python -B -X utf8 source/typefoundry.py
python -B -X utf8 source/check_type.py
```

生成器会写入 `fonts/` 下的两个 WOFF2、原 SVG 的副本，以及项目根目录 `output/blackflow/type/` 下的两个 OTF。核对脚本检查四个汉字的映射、82 条闭合轮廓与控制点、完整字标、英文覆盖范围、连写、花体和字距。

只有重绘插画时才需执行下列命令。生成森林远景、营地与前景时须按顺序运行，脚本会覆盖相应的 WebP 文件。

```powershell
foreach ($layer in "sky","engraving","animals","forest","camp","understory","relics","folio","receiver","threshold") {
  python -B -X utf8 "source/$layer.py"
  if ($LASTEXITCODE) { throw "绘图失败 $layer" }
}
```

## 离线交付

用上面的字体生成命令准备好 OTF 和 WOFF2 后，运行 `python -B -X utf8 source/pack_prototype.py`。脚本检查本地引用、插画和字体，再逐个核对 ZIP 中的文件。每页内嵌所需字体，同时保留供网站使用的独立 CSS、字体和授权说明。交付目录为项目根下的 `output/blackflow/`。

| 文件 | 内容 |
| --- | --- |
| `荆楚歌-黑流树海-离线原型.zip` | 完整原型，解压后打开 `index.html`。字体样张在 `fonts/index.html` |
| `荆楚歌-中英文字体.zip` | 独立试排页、原稿对照、WOFF2、CSS、用法和桌面 OTF |
| `荆楚歌-黑流树海-转场预览.mp4` | 21 秒无声演示，使用网页画面与原型的 Canvas 转场脚本合成，1600 × 900、30 帧每秒 |
| `封面.jpg`、`原型速览.jpg`、`手机预览.jpg`、`字体样张.jpg`、`转场分镜.jpg` | 供审阅的静态图，和视频一样单独导出 |
