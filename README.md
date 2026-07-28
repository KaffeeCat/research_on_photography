# Research on Photography

摄影器材与系统研究笔记，按传感器画幅 / 题材分类存放。

## 结构

```
research_on_photography/
├── m43/                         # 微型四分之三 (Micro Four Thirds)
│   ├── lens-comparison/         # 松下 / 奥林巴斯镜头对比（CSV + LaTeX）
│   └── my-gear/                 # 个人器材清单与套机指南
├── street-photography/          # 街拍轻便机对比
└── fullframe/                   # 全画幅
    └── used-value-kit/          # 二手高性价比机身+镜头对比与购买方案
```

## m43

| 目录 | 说明 |
|------|------|
| `lens-comparison/` | 官产 M43 镜头参数对比；`build_comparison.py` 生成 CSV 与 TeX |
| `my-gear/` | 现有机身/镜头/闪光灯清单，以及套机使用指南 |

## street-photography

| 文件 | 说明 |
|------|------|
| `street_compact_comparison.tex` | Xperia 1 V / ZV-1 / ZV-1 II / PowerShot V1 街拍对比 |

## fullframe

| 目录 | 说明 |
|------|------|
| `used-value-kit/` | 国内二手市场全画幅机身/镜头横向对比，按预算给出整机购买方案 |

## 编译 LaTeX

需本地安装 TeX 发行版（如 TeX Live / MiKTeX），在对应目录执行：

```bash
pdflatex camera_kit_guide.tex
pdflatex m43_lens_comparison.tex
pdflatex street_compact_comparison.tex
pdflatex used_ff_buying_guide.tex
```

中间产物（`.aux` / `.log` / `.toc` 等）已由 `.gitignore` 忽略；PDF 作为成品保留。
