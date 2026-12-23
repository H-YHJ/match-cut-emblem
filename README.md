# 实景成徽 · Match Cut Emblem

把实景里的线条接成校徽或品牌标志。这个中文 Codex Skill 帮你拆解参考片、挑选轮廓相似的镜头，再让每一笔从实物边缘出发，落到图形里。

## 一笔成凤 · 香港中文大学（深圳）

<a href="https://h-yhj.github.io/match-cut-emblem/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/H-YHJ/match-cut-emblem/gh-pages/media/memory-cover.jpg">
    <img width="100%" src="https://raw.githubusercontent.com/H-YHJ/match-cut-emblem/gh-pages/media/memory-preview.webp" alt="点击观看《一笔成凤》回忆版。拱门与倒影勾出盾形，黑天鹅的轮廓化为凤身，弧形座椅收成卷羽，最后显出紫金校徽。">
  </picture>
</a>

**[▶ 播放完整回忆版](https://h-yhj.github.io/match-cut-emblem/)**　横屏 · 42 秒 · 1080p · 60 fps　｜　[下载原片](https://github.com/H-YHJ/match-cut-emblem/raw/refs/heads/gh-pages/media/cuhksz-memory.mp4)　·　[素材与署名](docs/credits.md)

上方是约 11 秒的无声选段。点开原片，看看同一条线怎样在换景时接下去。

| 跳到镜头 | 看哪一笔 |
| --- | --- |
| [00:10　黑天鹅](https://h-yhj.github.io/match-cut-emblem/?t=9.70) | 亮线沿着喙、颈和胸腹走一圈，再缩进盾形，成为飞凤的身体。 |
| [00:14　圆环与月牙](https://h-yhj.github.io/match-cut-emblem/?t=14.08) | 湖畔雕塑的圆环越收越小，切到月牙时，圆心正好落在凤眼的位置。 |
| [00:21　图书馆](https://h-yhj.github.io/match-cut-emblem/?t=21.39) | 座椅的弧线卷进凤羽，下一镜书架的上下缘又接出了校训绶带。 |

## 安装到 Codex

复制这句话发给 Codex 即可安装。视频放在独立分支，安装时只需获取技能目录。

```text
请用 $skill-installer 从 H-YHJ/match-cut-emblem 仓库安装 skills/match-cut-emblem。
```

也可以手动将 [match-cut-emblem 文件夹](https://github.com/H-YHJ/match-cut-emblem/tree/main/skills/match-cut-emblem) 整体复制到 `~/.codex/skills/` 下。保留所有子目录，已有同名技能时请先比较版本。

## 用自己的素材试一次

准备一份清晰的校徽或标志，优先使用 SVG 或矢量 PDF，再附上几张照片或几段视频。需要跟音乐卡点时，把音频、片长和希望停在哪一句也一起交给 Codex。

```text
用 $match-cut-emblem 把我上传的校园照片做成一支校徽短片。
先挑出最像校徽的三处轮廓，标明每一笔从哪里起、换景时保留什么、最后落在哪里。
找不到合适的形状时，换一张照片或只取一小段，别直接沿着现成校徽描线。
先做一段 8 秒的横屏转场小样，保留已经画好的笔画。
```

Skill 提供选景和动画制作流程，以及比较轮廓的脚本。生成视频时，Codex 还需要根据你的素材编排镜头，并在可用的渲染环境中导出成片。

<details>
<summary><strong>制作方法、参考片拆解与轮廓匹配工具</strong></summary>

- [制作流程](skills/match-cut-emblem/SKILL.md)介绍如何让一笔跨过多个镜头、把轮廓填成剪影，以及如何检查转场。
- [参考片笔记](skills/match-cut-emblem/references/observations.md)按时间拆解浙大、中科大、南大等案例，还记录了港中深其他版本的选材取舍。
- [几何检查指南](skills/match-cut-emblem/references/geometry.md)说明如何取样、判断拐点偏移和读懂误差。
- [轮廓匹配脚本](skills/match-cut-emblem/scripts/fit_contours.py)读取两组坐标，找出合适的旋转、缩放和平移。只有运行这个脚本时才需要 NumPy。

把指南里的 JSON 示例保存为 `pairs.json`，在本仓库根目录运行以下命令。

```sh
python3 -m pip install numpy
python3 skills/match-cut-emblem/scripts/fit_contours.py pairs.json -o fit.json
```

查看 `fit.json` 中的误差，再把轮廓叠回照片上检查。尤其要看喙尖、折角和羽片之间的凹口，这些地方即使只差几像素也很显眼。

</details>
