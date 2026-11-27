<div align="center">

<img src="assets/icon.png" alt="Bracken & Stone Theme logo - a bracken frond" width="160">

# Bracken & Stone Theme

**Bracken green over pale stone — one quiet woodland in a light and a dark cut.**

[![Version](https://img.shields.io/badge/version-1.0.0-1E3F24?style=flat-square)](https://github.com/vaxicy/bracken-stone-theme)
[![VS Code](https://img.shields.io/badge/VS%20Code-%5E1.80.0-6A8464?style=flat-square&logo=visualstudiocode&logoColor=white)](https://code.visualstudio.com/)
[![Variants](https://img.shields.io/badge/variants-2-446344?style=flat-square)](#two-cuts)
[![License](https://img.shields.io/badge/license-Non--Commercial-AAA090?style=flat-square)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-vaxicy%2Fbracken--stone--theme-1E3F24?style=flat-square&logo=github)](https://github.com/vaxicy/bracken-stone-theme)

[English](#-english) - [简体中文](#-简体中文)

</div>

---

## English

**Bracken & Stone Theme** pairs the green of bracken fronds with the pale grey of a
forest stone. The light cut keeps the stone as the surface and the deep moss as the accent;
the dark cut turns the scene into a shaded grove with a sand-stone glow.

<a id="two-cuts"></a>

### Two cuts

| Cut | Editor | Chrome | Accent |
|---|---|---|---|
| **Light** | stone `#E8E5E0` | sage stone `#D6D8CC` | deep moss `#446344` |
| **Dark** | shaded grove `#1E3F24` | deep grove `#16331C` | sand stone `#AAA090` |

### Screenshots

#### Light
![Bracken & Stone Light](store-assets/screenshots/en/screenshot-light.png)

#### Dark
![Bracken & Stone Dark](store-assets/screenshots/en/screenshot-dark.png)

### Install

1. Open **Extensions** (`Ctrl+Shift+X`), search **Bracken & Stone Theme**, click **Install**.
2. `Ctrl+K Ctrl+T` -> pick **Bracken & Stone Light** or **Bracken & Stone Dark**.

```bash
code --install-extension bracken-stone-theme-1.0.0.vsix
```

### What's tuned

- **144 hand-placed UI colours** per cut, with matching syntax and semantic tokens.
- **De-collided bases.** The source card's pale `#EBEBD8` was 0.022 from luminous-morna;
  the greens were 0.014–0.020 from `olive-dream`. Every colour was shifted until its nearest
  neighbour was at least 0.04 away. Result: light 0.041+, dark 0.062+.
- Bracken green, stone grey and a single sand accent — four colours, two temperatures.

The full colour table lives in [`COLOR-SPEC.md`](COLOR-SPEC.md).

---

## 简体中文

**Bracken & Stone Theme** 把欧洲蕨的绿与林间石头的浅灰配成一对：浅色切面以石白做表面、
深苔做强调；深色切面则把场景压成林荫，只留沙石微光。

### 两个切面

| 切面 | 编辑区 | 工具栏 | 强调色 |
|---|---|---|---|
| **Light** | 石白 `#E8E5E0` | 灰石 `#D6D8CC` | 深苔 `#446344` |
| **Dark** | 林荫 `#1E3F24` | 深林 `#16331C` | 沙石 `#AAA090` |

### 截图

#### Light
![Bracken & Stone Light](store-assets/screenshots/en/screenshot-light.png)

#### Dark
![Bracken & Stone Dark](store-assets/screenshots/en/screenshot-dark.png)

### 安装

1. 在 VS Code 中打开 **扩展**（`Ctrl+Shift+X`），搜索 **Bracken & Stone Theme** 并点击 **安装**。
2. `Ctrl+K Ctrl+T` -> 选择 **Bracken & Stone Light** 或 **Bracken & Stone Dark**。

```bash
code --install-extension bracken-stone-theme-1.0.0.vsix
```

### 调校细节

- 每个切面 **144 个手工设定的 UI 颜色**，配成套的语法与语义 token。
- **底色避撞**：原卡浅色与 luminous-morna 差 0.022，绿色与 olive-dream 差 0.014–0.020；
  逐色挪开后，浅色最近邻 ≥ 0.041，深色 ≥ 0.062。
- 蕨绿、石灰与一点沙色——四色、两种色温。

完整配色表见 [`COLOR-SPEC.md`](COLOR-SPEC.md)。

---

## License

Non-Commercial License - see [LICENSE](LICENSE).
