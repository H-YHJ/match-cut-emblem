# 实景成徽 · match-cut-emblem

让实景中的一条边、一处转角或一段动作，接成校徽或标志中的一笔。这个中文 Codex Skill 用于拆解参考片、挑选实景、设计同形转场和核验成片。

例如，圆窗的边缘可以接到鹰眼，鹰眼再缩回凤凰的眼位。换景时，已经画好的盾形留在原处。若实景只能解释一处羽尖，就只取这一段，让相邻纹样在主体归位后显色。

## 安装到 Codex

在能访问此仓库的环境中，将下面这句话发给 Codex。

```text
请用 $skill-installer 从 https://github.com/H-YHJ/match-cut-emblem/tree/main/skills/match-cut-emblem 安装实景成徽。
```

也可以手动复制整个 [skills/match-cut-emblem](skills/match-cut-emblem) 文件夹到本机的 `~/.codex/skills/` 下。请保留子目录。若已有同名技能，先核对内容，避免覆盖本地修改。

## 使用示例

准备目标校徽或标志、可用的实景照片或视频，以及希望参考的转场片段。若有指定的音乐收尾、片长或画幅，也一并说明。

```text
用 $match-cut-emblem 帮我设计校徽生成短片。先看参考片里换景时保留了哪些笔画，
再从校园素材中找出适合盾顶、凤眼和羽尖的轮廓。校内找不到时可以用自然景物。
请先列出每一笔的实景出处和归位方式，避免直接描已有校徽，再做横竖屏预览。
```

## 技能内容

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](skills/match-cut-emblem/SKILL.md) | 选材、跨镜头接笔、填色与验收流程 |
| [参考片笔记](skills/match-cut-emblem/references/observations.md) | 浙大、中科大等案例的转场时码和港中深项目复盘 |
| [轮廓匹配指南](skills/match-cut-emblem/references/geometry.md) | 取样、对齐、方向与误差判断，含 JSON 示例 |
| [fit_contours.py](skills/match-cut-emblem/scripts/fit_contours.py) | 用 Python 和 NumPy 比较实景轮廓与目标路径 |
| [openai.yaml](skills/match-cut-emblem/agents/openai.yaml) | Codex 中的名称、简介与默认提示词 |

仅运行轮廓匹配脚本时需要 NumPy。将指南中的示例保存为 `pairs.json`，在仓库根目录运行以下命令。

```sh
python3 -m pip install numpy
python3 skills/match-cut-emblem/scripts/fit_contours.py pairs.json -o fit.json
```

脚本输出对齐矩阵和误差，供选景时比较。实际动画制作需要另行提供素材和渲染环境。本仓库不包含项目成片、原始照片、参考视频或音乐。
