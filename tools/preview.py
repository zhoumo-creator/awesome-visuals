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
required = "scene title effect format preview label prompt replace author origin status notes".split()


def load_card(path):
    directory = path.parent
    number = directory.name.split("-")[0]
    if not re.fullmatch(r"[0-9]{3,}-[a-z0-9-]+", directory.name) or int(number) in ids:
        raise ValueError(f"检查编号与目录名 {directory.name}")
    ids.add(int(number))
    c = json.loads(path.read_text(encoding="utf-8"))
    for key in required:
        if not isinstance(c.get(key), str) or not c[key].strip():
            raise ValueError(f"{path} 缺少 {key}")
    if not isinstance(c.get("featured"), bool):
        raise ValueError(f"{path} 需要布尔值 featured")
    if bool(c.get("before")) != bool(c.get("before_label")):
        raise ValueError(f"{path} 的对照图和说明需成对")
    if c.get("source"):
        url = urlsplit(c["source"])
        if url.scheme not in ("http","https") or not url.hostname or url.username or re.search(r'[\s<>"]', c["source"]):
            raise ValueError(f"{path} 原作链接无效")
    elif c["author"] != "Awesome Visuals":
        raise ValueError(f"{path} 外部作品需要原作链接")
    for name in [c["preview"], *c.get("links",{}).values()] + ([c["before"]] if c.get("before") else []):
        asset = directory / name
        if not re.fullmatch(r"[\w.-]+",name) or asset.is_symlink() or not asset.is_file():
            raise ValueError(f"{path} 检查素材 {name}")
    if "```" in c["prompt"]:
        raise ValueError(f"{path} 请移除 Prompt 外层代码围栏")
    return directory, number, c


def pictures(c):
    if c.get("before"):
        yield c["before"], c["before_label"]
    yield c["preview"], c["label"]


def md_case(directory, number, c, full=False):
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
        links += [f"[改法与验收]({base}README.md)", "[回目录](#cases)"]
    blocks = [title, f"{c['effect']}　**{c['format']}**", visual,
              "```text\n" + c["prompt"] + "\n```", c["replace"],
              f"{author} · {c['origin']} · {c['status']}"]
    if full:
        blocks.extend(["## 改法与验收", c["notes"]])
        links += ["[全部场景](../README.md)", "[回首页](../../README.md)"]
    blocks.append(" · ".join(links))
    return "\n\n".join(blocks)


def html_case(directory, number, c):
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
<footer><button type="button" aria-live="polite">复制 Prompt</button><span>{links}</span></footer>
<details><summary>怎么改成自己的内容？</summary>{esc(c['replace'])}<br>{esc(c['notes'])}</details>
<small>{author} · {esc(c['origin'])} · {esc(c['status'])}</small></section></article>"""


def build():
    for path in sorted(gallery.glob("*/case.json")):
        if path.is_symlink() or path.parent.is_symlink():
            raise ValueError(f"请使用仓库中的实际文件 {path}")
        cases.append(load_card(path))
    cases.sort(key=lambda item:int(item[1]))
    featured = [row for row in cases if row[2]["featured"]]
    if not featured:
        raise ValueError("请至少选择一条首页案例")
    scenes = list(dict.fromkeys(c["scene"] for _,_,c in cases))
    filters = '<button type="button" data-scene="" aria-pressed="true">全部</button>'
    filters += ''.join(f'<button type="button" data-scene="{esc(s)}" aria-pressed="false">{esc(s)}</button>' for s in scenes)
    page = (root/'tools/page.html').read_text(encoding="utf-8")
    intro = (root / "templates/intro.md").read_text(encoding="utf-8").strip()
    paragraphs = []
    for block in intro.split("\n\n"):
        block = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(block))
        block = block.replace("[Claude Skill](skills/visual-breakdown/SKILL.md)",
                              '<a href="skills/visual-breakdown/SKILL.md">Claude Skill</a>')
        paragraphs.append(f"<p>{block}</p>")
    page = page.replace('__INTRO__','\n'.join(paragraphs))
    outputs[root/'index.html'] = page.replace('__FILTERS__',filters).replace('__CASES__','\n'.join(html_case(*row) for row in cases))
    index = ["# 按场景找 Prompt","[回首页](../README.md)"]
    for scene in scenes:
        index.append(f"## {scene}")
        index.append("\n".join(f"- [{n} · {c['title']}]({d.name}/README.md)　{c['format']} · {c['status']}" for d,n,c in cases if c["scene"]==scene))
    outputs[gallery/"README.md"] = "\n\n".join(index)
    readme = ["# Awesome Visuals · Prompts & Claude Skills",
              intro, '<a id="cases"></a>', "## 你想做什么？",
              ' · '.join(f"[{c['scene']} {n}](#case-{n})" for _,n,c in featured) + " · [全部案例](gallery/README.md)"]
    for d,n,c in cases:
        outputs[d/'README.md'] = md_case(d,n,c,True)
        if c['featured']:
            readme.extend([f'<a id="case-{n}"></a>', md_case(d,n,c)])
    readme.append("下载仓库后，用浏览器打开 [index.html](index.html) 即可筛选场景和复制 Prompt。")
    outputs[root/"README.md"] = "\n\n".join(readme)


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
