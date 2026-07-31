# 卡口生态 · 社交媒体竖屏图

程序化生成的 **9:16（1080×1920）** 竖屏海报（吐槽向文案 + 经典镜头点菜单）。

## 方法（非 AIGC）

| 环节 | 工具 |
|------|------|
| 构图排版 | [Pillow](https://python-pillow.org/) |
| 背景照片 | [Unsplash](https://unsplash.com/license) |
| 数据 | 上级 `lens_counts.csv` / 研究 PDF |

## 生成

```bash
cd mount-ecosystem/social
python generate_posts.py
```

## 产出（15 张）

| 文件 | 钩子 |
|------|------|
| `01_series_cover.png` | 吐槽图鉴封面 |
| `02_hook_choose_mount.png` | 别急着买机身 |
| `03_ranking_lens_count.png` | 镜头数量撕逼现场 |
| `04_third_party.png` | 外卖开通率 |
| `05_classics_index.png` | 六大点菜指南 |
| `06_menu_sony.png` | 索尼 8 道镇店菜 |
| `07_menu_nikon.png` | 尼康 8 道镇店菜 |
| `08_menu_canon.png` | 佳能 8 道镇店菜 |
| `09_menu_fuji.png` | 富士 X 8 道镇店菜 |
| `10_menu_m43.png` | M4/3 8 道镇店菜 |
| `11_menu_lmount.png` | L 卡口 8 道镇店菜 |
| `12_decision_persona.png` | 器材人格测试 |
| `13_myth_busting.png` | 大底≠更多镜头 |
| `14_age_vs_count.png` | 同龄人发育比较 |
| `15_outro.png` | 收工彩蛋 |

素材归属见 `ATTRIBUTION.md`。
