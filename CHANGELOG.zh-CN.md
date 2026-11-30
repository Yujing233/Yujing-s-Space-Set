# 更新日志

*Yujing's Space Set* 的所有重要变更都记录在这里。
格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。

## [1.0] — 2026-11-30

首个公开版本。

### 新增

- 七座 Apollo 产业改为多格可放置物体：
  电子工厂（2×1）、化学提纯厂（3×1）、火箭引擎工厂（2×2）、登陆器工厂（2×2）、
  飞船工厂（2×3）、火箭工厂（3×4）、发射中心（3×7）。
- 发射中心合并为单个 3×7 物体，带 253 步动画循环：
  小门开启 → 大门（17 帧）→ 载箭运输车出库 → 停留 →
  8 帧升空 → 空车返回 → 大门关闭。
- 封面栏：四块扁平标题地砖（"YUJING'S" / "SPACE" / "SET" / 空白），
  为物体选单提供一行黄色标题，其下以 `Apollo` 子栏目呈现各物体。
- 英文（`##grflangid 0x01`）与简体中文（`##grflangid 0x56`）两份语言文件。
- `LICENSE`（未经改动的 GNU GPL v3 全文）与 `NOTICE`（版权人、上游出处、
  七条改动清单、源码声明）。
- `tools/fetch_license.py`，用于从 FSF 可复现地更新 `LICENSE`。
- `tools/make_dist.py`，用于组装 `dist/` 里的 BaNaNaS 上传包
  （一个 `.grf` 加 `readme.txt`、`license.txt`、`changelog.txt`）。

### 变更

- `PAD-launch.png` 重新量化到 OpenTTD 调色板；交付的文件用了 `nmlc` 拒收的调色板。
  44 色中 43 色精确映射，1 色取最近邻近似。
- `make_cover.py` 的标字改为新的套件名称；`gen_apollo_objects.py` 除所读取的
  精灵图集之外原样复用。
- 源码目录重组为 `gfx/`、`scripts/`、`tools/`，与 JPplusObjects 的仓库结构一致；
  生成器改为从仓库根目录运行（`python scripts/gen_space_objects.py`）。

### 移除

- 未从上游继承稀土矿、沙坑，以及未被引用的火箭燃料厂字符串与精灵。
- 未使用的 `LC_ROCKET_CELLS` / `LC_ROCKET_STEPS` 常量——出库改为按地格分段后即无引用。
  删除后编译出的 GRF 字节完全一致。

### 已知问题

- 升空尾焰是一组固定的 8 帧手绘画面——OpenTTD 无法让精灵淡出，
  所以火箭是靠爬出自身精灵的顶部消失，而非靠渐隐。
- 火箭按地格绘制，因此发射台西北侧的建筑可能裁掉它的尾焰。
- 本物体是纯装饰：不接收货物，也不产出任何东西。
