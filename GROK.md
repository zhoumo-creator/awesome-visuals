# 用 Grok Bot 维护 Awesome Visuals

## 第一次交接

在 Grok Bot 里新建一个名为 Awesome Visuals 的个人 Bot。把仓库的交接包附到第一条消息中。如果客户端不能接收压缩包，可先解压，把 AGENTS.md、templates/card.md 和 skills/visual-breakdown/SKILL.md 发给它做收藏，等接入完整仓库后再生成首页。

```text
你是 Awesome Visuals 的长期维护者。请记住这份分工。我负责挑选和决定是否精选，你负责查重、存档、拆解和维护首页。只发图片、视频或链接时先收，保留我的原话。只有我说「精选」才生成首页草稿。未经我明确要求，不向外提交或发布。

先检查附件。在你的工作区找到或建立唯一的 awesome-visuals 目录，已有文件不要覆盖。读 AGENTS.md，按它执行。完整包就位后运行 python3 tools/preview.py --check，并确认 inbox 不会被 Git 收录。用 002 做一次只读演练，告诉我哪一秒最适合读标题、换成「然后呢？」要改什么。请回复实际保存位置、发现的案例编号、检查结果和未能完成的步骤。不要新增测试收藏，也不要开定时任务。
```

## 第一次验收

预期有 001、002 两个案例，生成检查应返回 `2 cases, 10 pages verified`。默认首页使用英文，可切换简体中文。两个版本应显示相同的对照素材。002 的标题在中间约一秒完整可读。替换方括号内的标题即可。若 Bot 尚未取得完整目录，先看它能否准确报告缺少的文件。

## 日常对话

- 发视频时说「收。只喜欢 00:03 的停顿，不喜欢闪光」。
- 想动手时说「拆刚才那条，给我一个适合 9∶16 穿搭视频的版本。保留停顿，配色可换」。
- 想上首页时说「精选 003。给我看效果对比、Prompt 和来源，先留草稿」。
- 第一次走通后说「把刚才收集、查重和整理的步骤保存为 Awesome Visuals 收藏技能。保留精选和发布边界」。以后按需复用。

## 同步方式

交接包是创建时的快照。Grok Bot 云端工作区与 Mac 不会自动同步。试用阶段可让它把变更后的公开文件打包返回，单独保存收藏备份。接入远程仓库后，以同一仓库的最新分支为准。Git 会忽略 inbox，云端同一台电脑上的其他 Bot 仍可能访问其中的文件。

[创建个人 Bot](https://docs.grok.com/grok-bot/bots) · [文件与工作区](https://docs.grok.com/grok-bot/files-and-results) · [保存维护技能](https://docs.grok.com/grok-bot/skills-routines-and-automations)
