# Awesome Visuals · Prompts & Claude Skills

**English** · [简体中文](README.zh-CN.md)

**Let’s use AI to keep our bookmarks from gathering dust.**

If you’re like me and want to build better websites and products, welcome to **Awesome Visuals** 👋

Maybe you’re designing a beautiful slide deck, making a video with a look all its own, or figuring out how to tell a story with pictures. I started this project for that moment when you’re staring at a blank canvas with a whole folder of ideas you love. How do you actually use one?

Sometimes I save an entire video for a single second. The title lands, everything pauses for a beat, and I rewind. Could I borrow that pause for a product demo so people catch the one step that matters?

**I love motion, retro design, and anything that makes me look twice.** Type that seems to leap off the page. The grain on an old magazine cover. Two bright colors I’d never think to put together.

I turn those details into **prompts** you can try. Where possible, I put two versions side by side and change just one thing so you can see what it does. Pick an example, copy the prompt, and swap in your own words where you see brackets. You can also use the [Claude Skill](skills/visual-breakdown/SKILL.md) to break down an image or video you’ve saved.

<a id="cases"></a>

## What do you want to make?

[Article cover 001](#case-001) · [Video intro 002](#case-002) · [All examples](gallery/README.md)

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

Download the repository and open [index.html](index.html) in a browser to filter examples and copy prompts.
