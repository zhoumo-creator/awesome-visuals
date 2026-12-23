# Awesome Visuals · Prompts & Claude Skills

**English** · [简体中文](README.zh-CN.md)

**Let’s use AI to keep our bookmarks from gathering dust.**

Welcome to **Awesome Visuals** 👋 In my product and go-to-market (GTM) work, I keep coming back to two questions. Can someone visiting our website for the first time tell at a glance what the product can do for them? What will they remember about the page after they close the tab?

**This collection reflects my taste.** I love motion, retro design, and anything that makes me look twice. Type that seems to leap off the page. The grain on an old magazine cover. Two bright colors I’d never think to put together.

Sometimes I save an entire video for a single second. The title lands, everything pauses for a beat, and I rewind. Could I borrow that pause for a product demo so people catch the one step that matters?

I turn those details into **prompts** for building better websites and products, designing beautiful slides, and making videos with a look of their own. Whenever I can, I change one thing and show both versions side by side. Pick a scene, copy the prompt, and make it yours. You can also use the [Claude Skill](skills/visual-breakdown/SKILL.md) to break down your own bookmarks.

**I’d love to meet people who care this much about the details.** If you work in product or GTM, or you’re particular about how a story looks on screen, [show me a visual you keep coming back to](https://github.com/zhoumo-creator/awesome-visuals-skills-prompt/issues/new). What caught your eye? Where would you try it? Let’s make something together.

<a id="cases"></a>

## What do you want to make?

[Article cover 001](#case-001) · [Video intro 002](#case-002) · [Product demo 003](#case-003) · [Retro poster 004](#case-004) · [Pixel Art Builder 005](#case-005) · [All examples](gallery/README.md)

<a id="case-001"></a>

## 001 · Article cover · Lift a flower off the page with a blue shadow

The flower stays put. A crisp blue edge makes it look like a paper cutout.　**SVG · 4∶3**

| No shadow | Hard blue shadow |
| --- | --- |
| [![No shadow](gallery/001-bloom/flat.png)](gallery/001-bloom/flat.png) | [![Hard blue shadow](gallery/001-bloom/cover.png)](gallery/001-bloom/cover.png) |

```text
Create a 1200 × 900 SVG cover with a cream background.
Set [Bloom!] in large, bold black type at the top left.
Draw a pink flower at the bottom right, cropped by the frame.
Place a solid blue copy behind it, offset down and to the right, with no blur.
Keep the bottom left open and the full title legible.
```

Replace [Bloom!] with a short title like “Weekend Lab.”

Awesome Visuals · Prompt written from the example · Code demo · Prompt untested

[SVG source](gallery/001-bloom/cover.svg) · [Customize and check](gallery/001-bloom/README.md) · [Back to examples](#cases)

<a id="case-002"></a>

## 002 · Video intro · Give the title a second to land

A one-second pause gives viewers time to read a short title in a three-second intro.　**HTML animation · 3 s**

| Continuous motion | One-second pause |
| --- | --- |
| [![Continuous motion](gallery/002-hello/continuous.gif)](gallery/002-hello/continuous.gif) | [![One-second pause](gallery/002-hello/preview.gif)](gallery/002-hello/preview.gif) |

```text
Build a looping 4∶3 animation in a single HTML file.
Center [hello.] in bold blue type on a lime green background.
Cover it with a row of overlapping blue ovals.
Slide the ovals to the right one after another over the first second.
Hold for about one second, then slide them back over the final second.
Keep the title still throughout.
```

Replace [hello.] with “What’s next?” For a longer title, hold for 1.5 seconds and extend the loop to 3.5 seconds.

Awesome Visuals · Prompt written from the example · Code demo · Prompt untested

[Play MP4](gallery/002-hello/hello.mp4) · [Animation source](gallery/002-hello/animation.html) · [Customize and check](gallery/002-hello/README.md) · [Back to examples](#cases)

<a id="case-003"></a>

## 003 · Product demo · Tuck the Aura Ring behind the title

The rim meets the italic R. That small overlap gives a still opening frame depth before anything moves.　**Opening frame · 16∶9**

![A brushed titanium ring overlaps the serif title on warm paper](gallery/003-aura-ring/preview.jpg)

<details>
<summary>Show full prompt</summary>

```text
A restrained hardware product poster, landscape 16:9, like the opening frame of a product film.
Background: warm off-white paper (#F4F2EC) with a very fine, subtle paper-fiber texture, evenly lit, no vignette, lots of empty space.
Title: large high-contrast serif type centered in the upper third, reading "Aura Ring" in near-black. "Aura" in roman serif, "Ring" in italic serif, with a period after "Aura". The letterforms are elegant and editorial, similar to a modern Didone/transitional serif.
Subject: a single 3D-rendered titanium smart ring, centered, tilted about 35 degrees and seen from slightly above, so the oval opening faces the upper left. The outer band is brushed satin titanium, silver-gray with soft gradient reflections; the inner band is dark graphite with faint reflections. A thin vertical seam line runs across the outer band on the right side. The top edge of the ring slightly overlaps and passes behind the lower part of the title letters.
Lighting: soft, diffused studio light from the upper left, gentle soft shadow cast to the lower right of the ring on the paper.
Bottom center: two small lines of light gray sans-serif text: "A CONCEPT BY HEYPCB" in tiny uppercase, and below it "A flex circuit wrapped in titanium."
No navigation bar, no logos, no other objects. Clean, minimal, premium.
```

</details>

Try a watch titled “Orbit. Watch” with Watch in italics. Replace both credit lines and keep the rim just behind the letters.

[@justinplaygame](https://x.com/justinplaygame/status/2134761467333484557) · Prompt reconstructed from the opening frame · OpenAI ImageGen preview · English prompt

[Customize and check](gallery/003-aura-ring/README.md) · [Back to examples](#cases)

<a id="case-004"></a>

## 004 · Retro poster · Run a fold through a newsprint headline

A crease bends the word “long.” Rough paper edges and uneven ink make a digital poster feel like a full-page newspaper ad.　**Poster · 3∶4**

![A white four-line headline on folded charcoal newsprint on a wooden table](gallery/004-newsprint/preview.jpg)

<details>
<summary>Show full prompt</summary>

```text
A realistic overhead photograph, portrait 3:4, of a full-page newspaper advertisement spread open on a warm light-brown wooden table with visible wood grain. The newspaper page fills most of the frame, seen from directly above, with slightly uneven, torn white paper edges at the top and bottom and narrow white margins on the left and right.
The advertisement itself is a solid dark charcoal-gray full-page panel with visible newsprint grain, mottled ink texture, faint scratches and slightly uneven tone. A horizontal fold crease runs across the middle of the page, casting a soft shadow line, and the letters that cross the crease are slightly bent by the fold.
Typography, all in white:
- Near the top, a small centered line of uppercase, widely letter-spaced sans-serif: "WEEKEND NOTES,"
- In the center, a very large light-weight geometric sans-serif headline, stacked and left-aligned on four lines: "Design" / "for the" / "long" / "run." The fold crease crosses the lower part of the headline.
- Below the headline, a white handwritten signature scribble, and under it two small lines of white uppercase sans-serif: "STUDIO NOTES" / "CREATIVE DIRECTION".
- At the bottom left of the gray panel, a small lowercase sans-serif wordmark "paper"; at the bottom right, a small white QR code.
Soft natural daylight, neutral color, documentary photo feel. No other text, no political slogans, no people.
```

</details>

Write the headline one line at a time, e.g. “Take” / “the” / “scenic” / “route.” Place the crease across line three. Replace the signature and use your own tested QR code.

[@alexandr_wang](https://x.com/alexandr_wang/status/1881679669176746039) · Prompt reconstructed from the photo with new copy · OpenAI ImageGen preview · English prompt

[Customize and check](gallery/004-newsprint/README.md) · [Back to examples](#cases)

<a id="case-005"></a>

## 005 · Pixel Art Builder · A morning in a 1990s hutong

Scanlines give the courtyard the glow of an old TV. In the clean edit, the window lattice and the steam above the mug stand out.　**PNG · 3∶2**

| With scanlines · Original generation | Without scanlines · AI edit |
| --- | --- |
| [![With scanlines · Original generation](gallery/005-pixel-art-builder/scanlines.png)](gallery/005-pixel-art-builder/scanlines.png) | [![Without scanlines · AI edit](gallery/005-pixel-art-builder/clean.png)](gallery/005-pixel-art-builder/clean.png) |

<details>
<summary>Show full prompt</summary>

```text
Pixel art, 8-bit look, low-resolution mosaic texture.
Saturated retro palette, mainly red and indigo, with scanline noise.
An old hutong at dawn, medium shot, straight on. Faded Spring Festival couplets on gray brick walls,
warm light through wooden lattice windows, a cargo tricycle loaded with baskets of Chinese cabbage.
Cool shafts of light fall through a skylight. Rim light traces the figures against deep, high-contrast shadows.
A warm, slightly nostalgic atmosphere, set in the 1990s.
```

</details>

For a launch graphic, swap the cabbage cart for a demo kiosk and leave one side clear for your headline. Use the five-part template below to change the scene.

Awesome Visuals · Adapted from a five-part Chinese prompt template · OpenAI ImageGen · Chinese prompt tested · English translation untested

[Five-part template + examples](gallery/005-pixel-art-builder/builder.md) · [中文模板](gallery/005-pixel-art-builder/builder.zh-CN.md) · [Customize and check](gallery/005-pixel-art-builder/README.md) · [Back to examples](#cases)

Download the repository and open [index.html](index.html) in a browser to filter examples and copy prompts.
