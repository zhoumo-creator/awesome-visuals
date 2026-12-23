# Awesome Visuals · Prompts & Claude Skills

[English](README.md) · **简体中文**

**希望 AI 让大家的收藏不再吃灰！**

欢迎来 **Awesome Visuals** 👋 做产品和 GTM 时，我常想两个问题。第一次打开官网的人，能不能一眼看懂这个产品能帮自己做什么？关掉网页以后，还记不记得它的样子？

**这个仓库也藏着我的审美偏好。** 我偏爱动感和复古，也喜欢一切让我眼前一亮的画面。一行像要跳出画框的字，旧杂志封面上细细的印刷颗粒，或是两种我从没想过能搭在一起的亮色。

有时候，让我收藏一整条视频的，只有一秒。片头的字一出来，画面忽然停了一拍。我会忍不住倒回去看。要是把这一拍用在产品演示里，能不能让人刚好看清最关键的那一步？

我把这些细节拆成能直接用的 **Prompt**，尽量让两个版本只差一处，方便你看清效果。想把网页和产品做得更好，做一份漂亮的 PPT，或是创作一支独树一帜的视频，都可以挑个场景，复制提示词，换成自己的内容。你也可以用 [Claude Skill](skills/visual-breakdown/SKILL.zh-CN.md) 拆解自己的收藏。

**我也想在这里认识一起做东西的伙伴。** 如果你也做产品、做 GTM，或是对画面很挑剔，想用它讲好一个故事，欢迎[分享一个让你反复回看的画面](https://github.com/zhoumo-creator/awesome-visuals-skills-prompt/issues/new)。哪个细节打动了你？你想把它用在哪儿？我们可以一起试试。

<a id="cases"></a>

## 你想做什么？

[文章封面 001](#case-001) · [视频开场 002](#case-002) · [产品演示 003](#case-003) · [复古海报 004](#case-004) · [像素风拼装模板 005](#case-005) · [全部案例](gallery/README.zh-CN.md)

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

<a id="case-003"></a>

## 003 · 产品演示 · 让 Aura Ring 从标题后面探出来

戒指上沿与斜体 R 交叠。产品还没动，开场画面就有了前后层次。　**开场静帧 · 16∶9**

![米白纸面上，钛金属戒指与衬线标题相叠](gallery/003-aura-ring/preview.jpg)

<details>
<summary>展开完整 Prompt</summary>

```text
制作一张克制的硬件产品海报，横版 16:9，像产品短片的第一帧。
背景用暖米白色纸张（#F4F2EC），带极细的纸纤维纹理。光线均匀，无暗角，大量留白。
在画面上方三分之一处居中排近黑色大标题「Aura. Ring」。用笔画粗细对比强烈的衬线字，接近现代迪多体或过渡型衬线体。「Aura」用正体，后加句点，「Ring」用斜体。
中央只放一只 3D 渲染的钛金属智能戒指，倾斜约 35 度，略微俯视，椭圆开口朝左上方。外圈为银灰色缎面拉丝钛金属，带柔和渐变反光，内圈为深石墨色，反光微弱。外圈右侧有一条细竖缝。戒指上沿与标题下缘略微重叠，从字母后方穿过。
柔和的影棚漫射光从左上方照来，在纸面右下方投出淡淡的软阴影。
底部居中排两行浅灰色无衬线小字，第一行用极小的大写字母写「A CONCEPT BY HEYPCB」，第二行写「A flex circuit wrapped in titanium.」。
不要导航栏、标志或其他物件，画面简洁精致。
```

</details>

试试把戒指换成手表，标题改为「Orbit. Watch」，保留 Watch 的斜体，让表圈上沿藏在字母后面。记得替换底部两行署名。

[@justinplaygame](https://x.com/justinplaygame/status/2134761467333484557) · 根据视频首帧反写 · OpenAI ImageGen 英文版预览 · 中文译文待试

[改法与验收](gallery/003-aura-ring/README.zh-CN.md) · [回目录](#cases)

<a id="case-004"></a>

## 004 · 复古海报 · 让一道报纸折痕穿过大标题

折痕把「long」轻轻折弯。再加上毛纸边和深浅不一的油墨，海报就像从报纸上撕下来的整版广告。　**海报 · 3∶4**

![木桌上摊开一张深灰色报纸，横折痕穿过四行白色大标题](gallery/004-newsprint/preview.jpg)

<details>
<summary>展开完整 Prompt</summary>

```text
拍一张写实的竖版 3:4 俯拍照片。一张整版报纸广告摊开在暖浅棕色木桌上，木纹清晰。从正上方拍摄，报纸占据画面大部分，上下白色纸边略有撕裂、参差不齐，左右留窄白边。
整版广告铺满深炭灰色，能看见新闻纸颗粒、斑驳油墨、细小划痕和轻微的色调不均。页面中央有一道横向折痕，投下柔和的阴影线，穿过折痕的字母也随纸面轻微弯折。
所有文字都用白色。
- 靠近顶部居中排一行小号大写无衬线字「WEEKEND NOTES,」，拉宽字距。
- 中央用极大的细体几何无衬线字，左对齐分四行排「Design」／「for the」／「long」／「run.」。让折痕穿过标题下半部。
- 标题下方放白色手写签名，再往下用小号大写无衬线字排两行「STUDIO NOTES」／「CREATIVE DIRECTION」。
- 灰色版面左下角放小写无衬线字标「paper」，右下角放一个白色小二维码。
柔和的自然日光，中性色调，纪实摄影质感。不要其他文字、政治口号或人物。
```

</details>

把标题按行写成「Take」／「the」／「scenic」／「route.」，让折痕穿过第三行。替换署名，发布前换上自己测过的二维码。

[@alexandr_wang](https://x.com/alexandr_wang/status/1881679669176746039) · 根据照片反写，另拟文案 · OpenAI ImageGen 英文版预览 · 中文译文待试

[改法与验收](gallery/004-newsprint/README.zh-CN.md) · [回目录](#cases)

<a id="case-005"></a>

## 005 · 像素风拼装模板 · 九十年代的胡同清晨

横向扫描线让小院像老电视里的画面。去掉扫描线，木窗格和搪瓷杯上方的热气更清楚。　**PNG · 3∶2**

| 有扫描线 · 首次生成 | 无扫描线 · AI 改图 |
| --- | --- |
| [![有扫描线 · 首次生成](gallery/005-pixel-art-builder/scanlines.png)](gallery/005-pixel-art-builder/scanlines.png) | [![无扫描线 · AI 改图](gallery/005-pixel-art-builder/clean.png)](gallery/005-pixel-art-builder/clean.png) |

```text
像素艺术风格，8位像素质感，低分辨率马赛克纹理，
高饱和复古色系，红与靛蓝主色，加入扫描线噪点效果。
清晨老胡同，中景，正视角，青砖墙贴褪色春联，
木格窗透出暖光，三轮板车装白菜筐。
天窗漏下冷色光束，人物轮廓光勾勒，
强对比暗部。营造出温馨且略带怀旧的氛围，
时间设定为上世纪九十年代。
```

做新品发布图时，可以把白菜车换成产品体验台，在一侧给标题留白。下方的五模块模板里还有其他场景可以套用。

Awesome Visuals · 整理自中文五模块拼装模板 · OpenAI ImageGen · 中文原文已实测

[五模块模板和场景示例](gallery/005-pixel-art-builder/builder.zh-CN.md) · [English template](gallery/005-pixel-art-builder/builder.md) · [改法与验收](gallery/005-pixel-art-builder/README.zh-CN.md) · [回目录](#cases)

下载仓库后，用浏览器打开 [index.zh-CN.html](index.zh-CN.html) 即可筛选场景和复制 Prompt。
