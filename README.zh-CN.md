# Yujing's Space Set

[English](README.md) | **简体中文**

把 **Apollo Rocket Industry Set**（AIRS，阿波罗火箭工业套件）重制为 OpenTTD
的*可放置物体*。

这个 NewGRF 把 AIRS 里那些建筑原样变成物体：想放哪里就放哪里；其中「发射中心」
还会按计时器跑完一整套发射流程动画。

- **美术**：© 2019 Erato Nysiad，来自 Apollo Rocket Industry Set
- **发射精灵图（`PAD-launch.png`）、物体代码、动画时序、构建脚本、翻译**：© 2026 Yujing

---

## 发射中心动画

一条 253 步的循环动画（`animation_speed: 4`，即每步 16 tick，一整轮约
1.8 个游戏月）。顺序如下：

1. **待机** —— 门全关（87 步）
2. **侧门**滑开（3 步）
3. **正门**开启，17 帧；侧门在这期间关上
4. **出库**（58 步）—— 运输车把火箭从总装大楼开出，沿轨道越过坡道，送上发射台
5. **停留**（6 步）—— 火箭立在发射台上
6. **升空**（8 步）—— 火箭爬升并飞出画面，尾焰留在导流槽里
7. **返回**（58 步）—— *空*运输车开回总装大楼
8. **正门关闭**（16 步）

第 4 步和第 7 步用两套精灵：装载状态用 `MLPT.png` / `PAD.png`，空车状态用
`MLPT-empty.png` / `PAD-empty.png`。升空帧来自 `PAD-launch.png`。

## 安装

1. 把 `dist/yujing_space_set.grf` 复制到 OpenTTD 的 `newgrf` 目录
   （Linux 是 `~/.local/share/openttd/newgrf`，Windows 是
   `Documents/OpenTTD/newgrf`）。
2. 打开 OpenTTD：**NewGRF Settings → Add**，选中本套件，应用。
3. 进游戏后打开**物体**工具栏，选 *Yujing's Space Set* 这一栏，建筑在
   **Apollo** 子栏目下。

## 从源码构建

依赖：Python 3、[Pillow](https://python-pillow.org/)、
[NML](https://github.com/OpenTTD/nml)（`nmlc` 0.8.0 或更新）。

```sh
python gen_space_objects.py
nmlc -l lang --default-lang=english.lng yujing_space_set.nml
```

这会从 PNG 图集重新生成 `yujing_space_set.nml`，并编译成
`yujing_space_set.grf`。

重新生成许可证文件（NOTICE 声明块 + GNU GPL v3 全文）：

```sh
python tools/make_license.py --fetch
```

## 相对上游 Apollo Rocket Industry Set 的改动

上游是一套**产业** NewGRF。这里把它的美术重制为**物体**，除下述几处外精灵未作改动：

1. 发射中心合并为一个 3×7 的物体，带一条 253 步的动画循环。
2. 上游 PNG 图集里编好却从未被引用的动画帧现在用上了：`MLPT.png` 里 22 帧的
   运输车序列、`PAD.png` 第 1–5 行的 20 格「火箭就位」加 20 格坡道，以及
   `VAB.png` 第 1 行的滑动闸门变体。
3. 新增精灵 `MLPT-empty.png`、`PAD-empty.png` 和 `PAD-launch.png`。
4. 物体选单的栏目名与描述为新增。
5. 未收录上游的：稀土矿（Rare Earth Metal Mine）、沙坑（Sand Pit）。上游语言文件里的
   “Rocket Fuel Factory”只有名称字符串，从来没有产业定义也没有美术，没有东西
   可以转换。

## 许可

**GNU 通用公共许可证第 3 版或更高版本**（GPLv3+）——
<https://www.gnu.org/licenses/gpl-3.0.html>

- **美术**：© 2019 Erato Nysiad，来自 Apollo Rocket Industry Set
- **发射精灵图（`PAD-launch.png`）、物体代码 / 动画时序 / 构建脚本 / 翻译**：
  © 2026 Yujing

法律全文、上游署名声明块与完整改动清单见 [LICENSE](LICENSE)。

**源代码**（GPL v3 §6 与 BaNaNaS TOS §1.3 的要求）：
<https://github.com/Yujing233/Yujing-s-Space-Set>

## 致谢

- **美术**：Erato（Erato Nysiad）—— *Apollo Rocket Industry Set 1.0*，2019 年 7 月 16 日
- **沿自上游的致谢**：OpenGFX 的制作者（初级产业美术）、andythenorth 与
  WoozyDragon4018（驳船），以及 Gwyd、jfs、Eddi 和 Andrew350（致谢名单）。
  驳船与初级产业精灵在本套件中并未使用。
- **构建工具**：[NML](https://github.com/OpenTTD/nml)，由 OpenTTD 团队开发
