# Denia 达妮娅 — Antigravity UI Theme

以《鸣潮》（Wuthering Waves）角色 **达妮娅（Denia）** 为主题的 Antigravity UI 主题插件，包含 **浅色（演出形态）** 与 **深色（崩解形态）** 两套同名配对配色，以及定制的 Home 角色壁纸与动态 SVG 泡泡 Chat 壁纸。

---

## 预览

### 浅色主题 · 演出形态（Chat 动态壁纸）
取自角色立绘的 **樱粉 → 薰衣草紫 → 天空蓝** 梦幻渐变，搭配半透明彩虹泡泡、金色六芒星、旋转晶体星与扫过左侧的丝带。

![浅色 Chat 预览](previews/chat-light.png)

### 深色主题 · 崩解形态（Chat 动态壁纸）
呼应达妮娅「崩解形态」设定：**虚空暗紫夜幕 + 泡泡糖粉**，右上与左下点缀二次元风格 **黑洞（吸积盘光环 + 漩涡臂 + 螺旋吸入粒子）**，辅以漂浮的暗核、星点与半透明泡泡。

![深色 Chat 预览](previews/chat-dark.png)

> Home（New chat）页面使用 `assets/denia.jpg` 角色原图，顶部完整展示，向下自然淡入主题背景色。
> 动画支持 `prefers-reduced-motion: reduce`，在系统开启「减少动态效果」时自动静止。

---

## 配色方案

所有正文、主按钮、链接、状态色及代码高亮配色均通过 **WCAG 对比度** 校验（正文与主按钮 ≥ 4.5:1，高亮与注释 ≥ 3:1）。

| Token | 浅色（演出形态） | 深色（崩解形态） |
| :--- | :---: | :---: |
| `background` | `#fdf4fa` | `#160e1f` |
| `foreground` | `#3d2340` | `#f6e6f1` |
| `primary` | `#c2307a` | `#f58bc0` |
| `primaryForeground` | `#ffffff` | `#2a0f22` |
| `codeForeground` | `#9b3fb5` | `#d7a8ff` |
| `sidebar` | `#f7e7f4` | `#100917` |
| `card` | `#fffafd` | `#241830` |
| `link` | `#2a74ad` | `#e7a6ff` |

---

## 安装方法

### 方式一：下载压缩包（推荐）
1. 在本仓库 **Releases** 页面下载 `denia-theme-v1.0.0.zip`（或使用本仓库根目录中的 `dist/denia-theme-v1.0.0.zip`）。
2. 将压缩包内的 `denia-theme` 文件夹解压到 Antigravity 全局插件目录：
   - **Windows：** `%USERPROFILE%\.gemini\config\plugins\denia-theme`
   - **macOS / Linux：** `~/.gemini/config/plugins/denia-theme`
3. 确认最终目录结构如下：
   ```text
   ~/.gemini/config/plugins/denia-theme/
   ├── plugin.json
   ├── themes/
   │   ├── denia-light.json
   │   └── denia-dark.json
   └── assets/
       ├── denia.jpg
       ├── bubbles-light.svg
       └── bubbles-dark.svg
   ```
4. 在 Antigravity 中打开 **Settings > Appearance > Preset**（或在自定义插件的 **Denia 达妮娅** 卡片下点击 **Apply**），选择 **Denia 达妮娅** 即可生效。

### 方式二：通过 Git 克隆
```bash
# macOS / Linux
git clone https://github.com/ultraman-xiaoxin/denia-antigravity-theme.git ~/.gemini/config/plugins/denia-theme

# Windows (PowerShell)
git clone https://github.com/ultraman-xiaoxin/denia-antigravity-theme.git "$env:USERPROFILE\.gemini\config\plugins\denia-theme"
```

---

## 自定义与重新生成壁纸

如果你想调整泡泡数量、透明度、漂浮速度，或者黑洞的大小与位置，可以直接修改 [`scripts/gen_bubbles.py`](scripts/gen_bubbles.py) 后运行：

```bash
python scripts/gen_bubbles.py
```

脚本会重新生成 `assets/bubbles-light.svg` 和 `assets/bubbles-dark.svg`（Antigravity 会自动刷新插件资源）。

主要可调参数：
- `bubble_op`：整体泡泡透明度（当前浅色 `0.5`、深色 `0.4`）
- `n`：泡泡数量（浅色 `24`、深色 `22`）
- `black_hole(...)`：深色模式下主黑洞与远景黑洞的坐标、半径、倾角、旋转速度与粒子数量

---

## 目录结构

```text
denia-antigravity-theme/
├── plugin.json                  # Antigravity 插件清单
├── themes/
│   ├── denia-light.json         # 浅色主题配色与语法高亮
│   └── denia-dark.json          # 深色主题配色与语法高亮
├── assets/
│   ├── denia.jpg                # Home 页面角色壁纸
│   ├── bubbles-light.svg        # 浅色 Chat 动态泡泡 SVG
│   └── bubbles-dark.svg         # 深色 Chat 动态黑洞与泡泡 SVG
├── previews/
│   ├── chat-light.png           # 浅色 Chat 壁纸静态预览
│   └── chat-dark.png            # 深色 Chat 壁纸静态预览
├── scripts/
│   └── gen_bubbles.py           # 动态 SVG 壁纸生成脚本
├── dist/
│   └── denia-theme-v1.0.0.zip   # 即开即用的插件打包压缩包
├── LICENSE
└── README.md
```

---

## 版权与声明

- 本项目的代码、主题配置文件与 SVG 生成脚本采用 [MIT License](LICENSE) 开源。
- 角色设定及 `assets/denia.jpg` 角色图片版权归《鸣潮》（Wuthering Waves / 库洛游戏）及原画作者所有，仅供个人桌面美化与学习交流，请勿用于商业用途。
