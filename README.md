# Sportneer VitaVest Step Babyblue

A standalone Codex skill and animated desktop companion: a blonde 2D chibi wearing a baby-blue Sportneer VitaVest, grey leggings, and white sneakers.

可独立安装的 Codex 技能与桌面伙伴，内置动画素材，无需 API Key、图片生成服务或 Pets 插件。

![Animation preview](assets/preview.gif)

## Download and install / 下载与安装

Select **Code → Download ZIP**, extract the download, then open a terminal in that folder:

```sh
python3 scripts/install.py
python3 scripts/install.py --verify
```

Windows users can use `py -3` instead of `python3`. Requires Python 3.9+. The installer uses only the standard library and works offline once downloaded.

Both the skill and pet are installed into `CODEX_HOME` (default `~/.codex`). For a different location:

```sh
python3 scripts/install.py --codex-home /path/to/your/codex-home
```

Matching files are kept; conflicting files cause an error instead of being overwritten. Other companions and app preferences are unchanged.

**Finish in the desktop app:** Settings → Pets → Refresh → select **Sportneer VitaVest Step Babyblue** → **Show pet**. You can also enter `/pet` to toggle the overlay. Reload skills or reopen the app if the skill is not listed.

**桌面显示步骤：** 设置 → Pets（伙伴）→ Refresh（刷新）→ 选择 **Sportneer VitaVest Step Babyblue** → Show pet（显示伙伴）。本地安装、账号选中和悬浮显示是不同状态；安装成功不代表悬浮窗已经打开。

Once the skill is discovered, ask Codex:

```text
Use $sportneer-vitavest-step-babyblue to install and verify the desktop companion.
```

## Included

- Transparent v2 sprite sheet: **1536 × 2288**, 192 × 208 cells.
- **9 states:** idle, right/left running, waving, jumping, failed, waiting, active work, review.
- **16 gaze directions**, clockwise from up.
- Local manifest, offline installer, SHA-256 asset integrity checks, GIF previews.

The vest zipper, seams, side laces, drawcord locks and Sportneer wordmark are retained. The wordmark is small at native desktop size.

Artwork was generated using image generation and assembled into a validated sprite sheet. The installer checks the exact bundled assets and PNG format; it is not a general validator for newly edited animations.

![Gaze loop](assets/look-loop.gif)

## Troubleshooting

Run `python3 scripts/install.py --verify`. Ensure this is the Codex home used by your desktop app, then refresh the Pets list. A cloud-account pet selection does not install this local package. The IDE extension does not provide this floating overlay.

See the [official Pets guide](https://learn.chatgpt.com/docs/pets) for current controls.

## Package layout

```text
SKILL.md
agents/openai.yaml
scripts/install.py
assets/pet.json
assets/spritesheet.png
assets/checksums.json
assets/preview.gif
assets/look-loop.gif
```
