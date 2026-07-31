# Research on Photography

摄影器材与系统研究笔记，按传感器画幅 / 题材分类存放。

## 结构

```
research_on_photography/
├── m43/                         # 微型四分之三 (Micro Four Thirds)
│   ├── body-by-theme/           # 松下 / 奥林巴斯机身分主题推荐
│   ├── lens-comparison/         # 松下 / 奥林巴斯镜头对比（CSV + LaTeX）
│   └── my-gear/                 # 个人器材清单与套机指南
├── street-photography/          # 街拍轻便机对比
├── fullframe/                   # 全画幅（跨品牌二手方案）
│   ├── used-value-kit/
│   └── lightweight-from-m43/    # 基于现有 M4/3 的轻量全画幅决策
├── sony/                        # 索尼 E 卡口专篇
│   ├── aps-c/                   # 半画幅机身 + 镜头搭配
│   ├── fullframe/               # 全画幅机身 + 镜头搭配
│   └── format-choice/           # 半画幅 vs 全画幅选型
└── mount-ecosystem/             # 主流卡口镜头生态丰富度对比
    └── social/                  # 竖屏社媒图（Pillow + Unsplash）
```

## m43

| 目录 | 说明 |
|------|------|
| `body-by-theme/` | 松下 / 奥林巴斯（OM）机身按主题选型：轻量、电影、夜间、风光、街拍、鸟类等 |
| `lens-comparison/` | 官产 M43 镜头参数对比；`build_comparison.py` 生成 CSV 与 TeX |
| `my-gear/` | 现有机身/镜头/闪光灯清单，以及套机使用指南 |

## street-photography

| 文件 | 说明 |
|------|------|
| `street_compact_comparison.tex` | Xperia 1 V / ZV-1 / ZV-1 II / PowerShot V1 街拍对比 |
| `g100d_8_18_vs_powershot_v1.tex` | G100D + 8–18 / 9mm f/1.7 vs PowerShot V1 街拍对比 |
| `powershot_v1_analysis.tex` | PowerShot V1 专篇：机身分析 + 镜头跨品类对比 |
| `v1_vs_r50v_14_30.tex` | PowerShot V1 vs EOS R50 V + RF-S 14–30mm 套机对比 |
| `v1_purchase_decision.tex` | V1 vs ZV-1 / II，以及配 M43 超广还是买 V1（基于现有器材） |

## fullframe

| 目录 | 说明 |
|------|------|
| `used-value-kit/` | 国内二手市场全画幅机身/镜头横向对比，按预算给出整机购买方案 |
| `lightweight-from-m43/` | 基于现有 M4/3 的轻量全画幅推荐，以及是否升级的决策 |

## sony

| 文件 | 说明 |
|------|------|
| `aps-c/sony_apsc_kit.tex` | 索尼 APS-C 机身罗列、镜头分析、场景套餐 |
| `fullframe/sony_ff_kit.tex` | 索尼全画幅机身罗列、镜头分析、预算套餐 |
| `format-choice/sony_apsc_vs_ff.tex` | 半画幅 vs 全画幅选型、镜头共用与升级路径 |

## mount-ecosystem

| 文件 / 目录 | 说明 |
|------|------|
| `lens_mount_richness.tex` | 索尼 E / 尼康 Z / 佳能 RF / 富士 X / M4/3 / L 卡口镜头丰富度对比 |
| `lens_counts.csv` | 各来源镜头数量汇总（调研底稿） |
| `social/` | 竖屏社媒图（Pillow + Unsplash，非 AIGC）；成品在 `social/output/` |

## 编译 LaTeX

需本地安装 TeX 发行版（如 TeX Live / MiKTeX），在对应目录执行：

```bash
pdflatex camera_kit_guide.tex
pdflatex m43_body_by_theme.tex
pdflatex m43_lens_comparison.tex
pdflatex street_compact_comparison.tex
pdflatex g100d_8_18_vs_powershot_v1.tex
pdflatex powershot_v1_analysis.tex
pdflatex v1_vs_r50v_14_30.tex
pdflatex v1_purchase_decision.tex
pdflatex used_ff_buying_guide.tex
pdflatex lightweight_ff_from_m43.tex
pdflatex lens_mount_richness.tex
pdflatex sony_apsc_kit.tex
pdflatex sony_ff_kit.tex
pdflatex sony_apsc_vs_ff.tex
```

中间产物（`.aux` / `.log` / `.toc` 等）已由 `.gitignore` 忽略；PDF 作为成品保留。

## 生成社媒竖屏图

```bash
cd mount-ecosystem/social
python generate_posts.py
```
