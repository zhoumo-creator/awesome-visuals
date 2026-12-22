# Awesome Visuals · Prompts & Claude Skills

[English](README.md) · **简体中文**

**希望 AI 让大家的收藏不再吃灰！**

如果你和我一样，想把网页和产品做得更好，欢迎来 **Awesome Visuals** 👋

这里也欢迎想做一份漂亮的 PPT、创作一支独树一帜的视频，或是用画面讲好一个故事的你。我做这个仓库，是想让我们下次打开空白画布时，知道怎么把收藏过的灵感用起来。

有时候，让我收藏一整条视频的，只有一秒。片头的字一出来，画面忽然停了一拍。我会忍不住倒回去看。要是把这一拍用在产品演示里，能不能让人刚好看清最关键的那一步？

**我偏爱动感和复古，也喜欢一切让我眼前一亮的画面。** 一行像要跳出画框的字，旧杂志封面上细细的印刷颗粒，或是两种我从没想过能搭在一起的亮色。

我把这些细节拆成能直接用的 **Prompt**，尽量让两个版本只差一处，方便你看清效果。挑个场景，复制提示词，把方括号里的内容换成自己的。也可以用 [Claude Skill](skills/visual-breakdown/SKILL.zh-CN.md) 拆解你收藏的图片和视频。

<a id="cases"></a>

## 你想做什么？

[文章封面 001](#case-001) · [视频开场 002](#case-002) · [全部案例](gallery/README.zh-CN.md)

<a id="case-001"></a>

## 001 · 文章封面 · 给亮色插画加一道蓝色硬阴影

花朵位置不变，蓝色边缘让花瓣从纸面上浮起来。　**SVG · 4∶3**

| 无阴影 | 蓝色硬阴影 |
| --- | --- |
| [![无阴影](gallery/001-bloom/flat.png)](gallery/001-bloom/flat.png) | [![蓝色硬阴影](gallery/001-bloom/cover.png)](gallery/001-bloom/cover.png) |

```text
请生成一张 1200×900 的 SVG 封面。奶油色底，左上放粗黑大标题 [Bloom!]。右下画一朵超出画面的粉色花，花后叠一层向右下错开的蓝色硬阴影。保留左下留白，确保标题完整可读。
```

把 [Bloom!] 换成短标题，如「周末实验」。

Awesome Visuals · 根据画面反写 · 代码演示 · Prompt 待试

[SVG 源文件](gallery/001-bloom/cover.svg) · [改法与验收](gallery/001-bloom/README.zh-CN.md) · [回目录](#cases)

<a id="case-002"></a>

## 002 · 视频开场 · 让片头停一秒，再收回标题

三秒里留出一秒读标题，适合片头和章节切换。　**HTML 动画 · 3 秒**

| 连续开合 | 停留约 1 秒 |
| --- | --- |
| [![连续开合](gallery/002-hello/continuous.gif)](gallery/002-hello/continuous.gif) | [![停留约 1 秒](gallery/002-hello/preview.gif)](gallery/002-hello/preview.gif) |

```text
请用单个 HTML 文件做 4∶3 循环动画。荧光黄绿底，中央用蓝色粗体写 [hello.]。先用一排重叠的蓝色椭圆遮住标题，前 1 秒依次向右滑开，停留约 1 秒，再用 1 秒滑回。标题全程固定。
```

把 [hello.] 换成「然后呢？」。长标题可将停顿改为 1.5 秒，总长改为 3.5 秒。

Awesome Visuals · 根据画面反写 · 代码演示 · Prompt 待试

[播放 MP4](gallery/002-hello/hello.mp4) · [动画源文件](gallery/002-hello/animation.html) · [改法与验收](gallery/002-hello/README.zh-CN.md) · [回目录](#cases)

下载仓库后，用浏览器打开 [index.zh-CN.html](index.zh-CN.html) 即可筛选场景和复制 Prompt。
