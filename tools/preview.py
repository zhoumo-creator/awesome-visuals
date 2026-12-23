"""Build the gallery, GitHub README and offline preview from public cases."""
import argparse
import json
import re
from html import escape as esc
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
gallery = root / "gallery"
cases = []
outputs = {}
ids = set()
required = "scene title effect format label prompt replace origin status notes".split()
languages = ("en", "zh-CN")


def filename(name, lang):
    return name if lang == "en" else name.replace(".", ".zh-CN.", 1)


def switch(lang):
    return ("**English** · [简体中文](README.zh-CN.md)" if lang == "en"
            else "[English](README.md) · **简体中文**")


def load_card(path):
    directory = path.parent
    number = directory.name.split("-")[0]
    if not re.fullmatch(r"[0-9]{3,}-[a-z0-9-]+", directory.name) or int(number) in ids:
        raise ValueError(f"检查编号与目录名 {directory.name}")
    ids.add(int(number))
    c = json.loads(path.read_text(encoding="utf-8"))
    for key in ("preview", "author"):
        if not isinstance(c.get(key), str) or not c[key].strip():
            raise ValueError(f"{path} 缺少 {key}")
    if not isinstance(c.get("featured"), bool):
        raise ValueError(f"{path} 需要布尔值 featured")
    for lang in languages:
        entry = c.get(lang, {})
        for key in required:
            if not isinstance(entry.get(key), str) or not entry[key].strip():
                raise ValueError(f"{path} 缺少 {lang}.{key}")
        if bool(c.get("before")) != bool(entry.get("before_label")):
            raise ValueError(f"{path} 的对照图和说明需成对")
        if "```" in entry["prompt"]:
            raise ValueError(f"{path} 请移除 Prompt 外层代码围栏")
    resources = set(c["en"].get("links", {}).values())
    if resources != set(c["zh-CN"].get("links", {}).values()):
        raise ValueError(f"{path} 中英文下载文件不一致")
    if c.get("source"):
        url = urlsplit(c["source"])
        if url.scheme not in ("http","https") or not url.hostname or url.username or re.search(r'[\s<>"]', c["source"]):
            raise ValueError(f"{path} 原作链接无效")
    elif c["author"] != "Awesome Visuals":
        raise ValueError(f"{path} 外部作品需要原作链接")
    for name in [c["preview"], *resources] + ([c["before"]] if c.get("before") else []):
        asset = directory / name
        if not re.fullmatch(r"[\w.-]+",name) or asset.is_symlink() or not asset.is_file():
            raise ValueError(f"{path} 检查素材 {name}")
    return directory, number, c


def pictures(c):
    if c.get("before"):
        yield c["before"], c["before_label"]
    yield c["preview"], c["label"]


def md_case(directory, number, c, lang, full=False):
    en = lang == "en"
    readme = filename("README.md", lang)
    guide = "Customize and check" if en else "改法与验收"
    all_cases = "All examples" if en else "全部场景"
    home = "Home" if en else "回首页"
    base = "" if full else f"gallery/{directory.name}/"
    images = list(pictures(c))
    if len(images)==2:
        labels = " | ".join(label.replace("|", "&#124;") for _,label in images)
        pair = " | ".join(f'[![{label}]({base}{name})]({base}{name})' for name,label in images)
        visual = f"| {labels} |\n| --- | --- |\n| {pair} |"
    else:
        visual = f"![{c['label']}]({base}{c['preview']})"
    title = ("# " if full else "## ") + f"{number} · {c['scene']} · {c['title']}"
    author = f"[{c['author']}]({c['source']})" if c.get("source") else c["author"]
    links = [f"[{key}]({base}{val})" for key,val in c.get("links",{}).items()]
    if not full:
        links += [f"[{guide}]({base}{readme})", "[Back to examples](#cases)" if en else "[回目录](#cases)"]
    prompt = "```text\n" + c["prompt"] + "\n```"
    if not full and len(c["prompt"]) > 350:
        summary = "Show full prompt" if en else "展开完整 Prompt"
        prompt = f"<details>\n<summary>{summary}</summary>\n\n{prompt}\n\n</details>"
    blocks = [title, f"{c['effect']}　**{c['format']}**", visual,
              prompt, c["replace"],
              f"{author} · {c['origin']} · {c['status']}"]
    if full:
        blocks.insert(1, switch(lang))
        blocks.extend(["## " + guide, c["notes"]])
        links += [f"[{all_cases}](../{readme})", f"[{home}](../../{readme})"]
    blocks.append(" · ".join(links))
    return "\n\n".join(blocks)


def html_case(directory, number, c, lang):
    en = lang == "en"
    base = f"gallery/{directory.name}/"
    images = ''.join(f'<figure><a href="{base}{img}"><img src="{base}{img}" alt="{esc(label)}"></a><figcaption>{esc(label)}</figcaption></figure>'
                     for img,label in pictures(c))
    links = ' · '.join(f'<a href="{base}{v}">{esc(k)}</a>' for k,v in c.get("links",{}).items())
    author = esc(c["author"])
    if c.get("source"):
        author = f'<a href="{esc(c["source"])}">{author}</a>'
    mode = 'pair' if c.get("before") else 'single'
    return f"""<article id="case-{number}" data-scene="{esc(c['scene'])}">
<div class="{mode}">{images}</div>
<section><div class="meta"><b>{number}</b>{esc(c['scene'])}　{esc(c['format'])}</div>
<h2>{esc(c['title'])}</h2><p>{esc(c['effect'])}</p>
<div class="prompt" style="white-space:pre-wrap">{esc(c['prompt'])}</div>
<footer><button type="button" aria-live="polite">{'Copy prompt' if en else '复制 Prompt'}</button><span>{links}</span></footer>
<details><summary>{'How to adapt it' if en else '怎么改成自己的内容？'}</summary>{esc(c['replace'])}<br>{esc(c['notes'])}</details>
<small>{author} · {esc(c['origin'])} · {esc(c['status'])}</small></section></article>"""


def build():
    for folder in gallery.iterdir():
        if folder.is_dir() and re.match(r"^\d{3,}-", folder.name) and not (folder/"case.json").is_file():
            raise ValueError(f"{folder.name} 缺少 case.json，只有收藏卡无法生成首页")
    for path in sorted(gallery.glob("*/case.json")):
        if path.is_symlink() or path.parent.is_symlink():
            raise ValueError(f"请使用仓库中的实际文件 {path}")
        cases.append(load_card(path))
    cases.sort(key=lambda item:int(item[1]))
    for lang in languages:
        localized = [(d, n, {**c, **c[lang]}) for d, n, c in cases]
        build_language(lang, localized)


def build_language(lang, cases):
    en = lang == "en"
    readme_name = filename("README.md", lang)
    html_name = filename("index.html", lang)
    skill_name = filename("SKILL.md", lang)
    featured = [row for row in cases if row[2]["featured"]]
    if not featured:
        raise ValueError("请至少选择一条首页案例")
    scenes = list(dict.fromkeys(c["scene"] for _,_,c in cases))
    all_label = "All" if en else "全部"
    filters = f'<button type="button" data-scene="" aria-pressed="true">{all_label}</button>'
    filters += ''.join(f'<button type="button" data-scene="{esc(s)}" aria-pressed="false">{esc(s)}</button>' for s in scenes)
    page = (root/'tools/page.html').read_text(encoding="utf-8")
    labels = {
        "LANG": lang,
        "SWITCH": ('<strong>English</strong> · <a lang="zh-CN" href="index.zh-CN.html">简体中文</a>' if en
                   else '<a lang="en" href="index.html">English</a> · <strong>简体中文</strong>'),
        "ABOUT": "Why Awesome Visuals?" if en else "为什么做 Awesome Visuals？",
        "FILTER": "Filter by use case" if en else "按用途筛选",
        "SKILL": "Visual breakdown skill" if en else "视觉拆解 Skill",
        "SKILL_FILE": skill_name,
        "TIP": ("Click an image to enlarge it. Open “How to adapt it” to see what you can change."
                if en else "点图可看大图。展开「怎么改成自己的内容？」查看可替换的细节。"),
        "COPIED": "Copied ✓" if en else "已复制 ✓",
        "SELECTED": "Selected · Copy manually" if en else "已选中，请手动复制",
    }
    for key,value in labels.items():
        page = page.replace(f"__{key}__",value)
    intro = (root / "templates" / filename("intro.md",lang)).read_text(encoding="utf-8").strip()
    intro = intro.replace("](../skills/", "](skills/")
    paragraphs = []
    for block in intro.split("\n\n"):
        block = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(block))
        block = block.replace(f"[Claude Skill](skills/visual-breakdown/{skill_name})",
                              f'<a href="skills/visual-breakdown/{skill_name}">Claude Skill</a>')
        block = re.sub(r"\[([^\]]+)\]\((https://github\.com/[\w.-]+/[\w.-]+/issues/new)\)",
                       r'<a href="\2">\1</a>', block)
        paragraphs.append(f"<p>{block}</p>")
    page = page.replace('__INTRO__','\n'.join(paragraphs))
    outputs[root/html_name] = page.replace('__FILTERS__',filters).replace('__CASES__','\n'.join(html_case(*row, lang) for row in cases))
    index = ["# Browse prompts by use case" if en else "# 按场景找 Prompt", switch(lang),
             "[Home](../README.md)" if en else "[回首页](../README.zh-CN.md)"]
    for scene in scenes:
        index.append(f"## {scene}")
        index.append("\n".join(f"- [{n} · {c['title']}]({d.name}/{readme_name})　{c['format']} · {c['status']}" for d,n,c in cases if c["scene"]==scene))
    outputs[gallery/readme_name] = "\n\n".join(index)
    all_cases = "All examples" if en else "全部案例"
    readme = ["# Awesome Visuals · Prompts & Claude Skills", switch(lang),
              intro, '<a id="cases"></a>', "## What do you want to make?" if en else "## 你想做什么？",
              ' · '.join(f"[{c['scene']} {n}](#case-{n})" for _,n,c in featured) + f" · [{all_cases}](gallery/{readme_name})"]
    for d,n,c in cases:
        outputs[d/readme_name] = md_case(d,n,c,lang,True)
        if c['featured']:
            readme.extend([f'<a id="case-{n}"></a>', md_case(d,n,c,lang)])
    readme.append("Download the repository and open [index.html](index.html) in a browser to filter examples and copy prompts." if en
                  else "下载仓库后，用浏览器打开 [index.zh-CN.html](index.zh-CN.html) 即可筛选场景和复制 Prompt。")
    outputs[root/readme_name] = "\n\n".join(readme)


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--check",action="store_true")
    check = args.parse_args().check
    build()
    for target, data in outputs.items():
        data = data.rstrip()+"\n"
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != data:
                raise SystemExit(f"需要重新生成 {target.name}")
        else:
            target.write_text(data, encoding="utf-8")
    print(f"{len(cases)} cases, {len(outputs)} pages " + ("verified" if check else "generated"))
