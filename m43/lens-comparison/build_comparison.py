# -*- coding: utf-8 -*-
"""Generate M43 Panasonic / Olympus lens comparison CSV + LaTeX."""
from __future__ import annotations

import csv
from pathlib import Path

# brand, name, year, type(prime/zoom), fl_mm, aperture, equiv_fl, equiv_bokeh,
# mfd_m, weight_g, filter_mm, ois, weather, notes
# fl_mm / aperture as display strings; numeric helpers for sorting in fl_sort

LENSES = [
    # ---- Panasonic primes ----
    ("Panasonic", "Lumix G Fisheye 8mm f/3.5", 2010, "prime", "8", "f/3.5", "16", "f/7", "0.10", 165, "—", False, False, "鱼眼"),
    ("Panasonic", "Leica DG Summilux 9mm f/1.7", 2022, "prime", "9", "f/1.7", "18", "f/3.4", "0.095", 130, "55", False, True, "暗光超广"),
    ("Panasonic", "Leica DG Summilux 12mm f/1.4", 2016, "prime", "12", "f/1.4", "24", "f/2.8", "0.20", 335, "62", False, True, ""),
    ("Panasonic", "Lumix G 14mm f/2.5", 2010, "prime", "14", "f/2.5", "28", "f/5", "0.18", 55, "46", False, False, "一代"),
    ("Panasonic", "Lumix G 14mm f/2.5 II", 2014, "prime", "14", "f/2.5", "28", "f/5", "0.18", 55, "46", False, False, ""),
    ("Panasonic", "Leica DG Summilux 15mm f/1.7", 2014, "prime", "15", "f/1.7", "30", "f/3.4", "0.20", 115, "46", False, False, ""),
    ("Panasonic", "Lumix G 20mm f/1.7", 2009, "prime", "20", "f/1.7", "40", "f/3.4", "0.20", 100, "46", False, False, "一代"),
    ("Panasonic", "Lumix G 20mm f/1.7 II", 2013, "prime", "20", "f/1.7", "40", "f/3.4", "0.20", 87, "46", False, False, "饼干"),
    ("Panasonic", "Leica DG Summilux 25mm f/1.4", 2011, "prime", "25", "f/1.4", "50", "f/2.8", "0.30", 200, "46", False, False, "一代"),
    ("Panasonic", "Leica DG Summilux 25mm f/1.4 II", 2019, "prime", "25", "f/1.4", "50", "f/2.8", "0.30", 205, "46", False, True, ""),
    ("Panasonic", "Lumix G 25mm f/1.7", 2015, "prime", "25", "f/1.7", "50", "f/3.4", "0.25", 125, "46", False, False, ""),
    ("Panasonic", "Lumix G Macro 30mm f/2.8", 2015, "prime", "30", "f/2.8", "60", "f/5.6", "0.105", 180, "46", True, False, "1:1 微距"),
    ("Panasonic", "Leica DG Nocticron 42.5mm f/1.2", 2014, "prime", "42.5", "f/1.2", "85", "f/2.4", "0.50", 425, "67", True, False, "人像旗舰"),
    ("Panasonic", "Lumix G 42.5mm f/1.7", 2015, "prime", "42.5", "f/1.7", "85", "f/3.4", "0.31", 130, "37", True, False, ""),
    ("Panasonic", "Leica DG Macro-Elmarit 45mm f/2.8", 2009, "prime", "45", "f/2.8", "90", "f/5.6", "0.15", 225, "46", True, False, "1:1 微距"),
    ("Panasonic", "Leica DG Elmarit 200mm f/2.8", 2017, "prime", "200", "f/2.8", "400", "f/5.6", "1.15", 1245, "77", True, True, "含 1.4x 增距"),
    # ---- Panasonic zooms ----
    ("Panasonic", "Lumix G Vario 7-14mm f/4", 2009, "zoom", "7-14", "f/4", "14-28", "f/8", "0.25", 300, "—", False, False, "超广"),
    ("Panasonic", "Leica DG Vario-Elmarit 8-18mm f/2.8-4", 2017, "zoom", "8-18", "f/2.8-4", "16-36", "f/5.6-8", "0.23", 315, "67", False, True, ""),
    ("Panasonic", "Leica DG Vario-Summilux 10-25mm f/1.7", 2019, "zoom", "10-25", "f/1.7", "20-50", "f/3.4", "0.28", 690, "77", False, True, "恒定大光圈"),
    ("Panasonic", "Lumix G Vario 12-32mm f/3.5-5.6", 2013, "zoom", "12-32", "f/3.5-5.6", "24-64", "f/7-11", "0.20", 70, "37", True, False, "饼干变焦"),
    ("Panasonic", "Lumix G X Vario 12-35mm f/2.8", 2012, "zoom", "12-35", "f/2.8", "24-70", "f/5.6", "0.25", 305, "58", True, True, "一代"),
    ("Panasonic", "Lumix G X Vario 12-35mm f/2.8 II", 2017, "zoom", "12-35", "f/2.8", "24-70", "f/5.6", "0.25", 305, "58", True, True, ""),
    ("Panasonic", "Leica DG Vario-Elmarit 12-35mm f/2.8 ASPH Power O.I.S.", 2022, "zoom", "12-35", "f/2.8", "24-70", "f/5.6", "0.15", 316, "58", True, True, "三代 DG"),
    ("Panasonic", "Leica DG Vario-Elmarit 12-60mm f/2.8-4", 2017, "zoom", "12-60", "f/2.8-4", "24-120", "f/5.6-8", "0.20", 320, "62", True, True, ""),
    ("Panasonic", "Lumix G Vario 12-60mm f/3.5-5.6", 2016, "zoom", "12-60", "f/3.5-5.6", "24-120", "f/7-11", "0.20", 210, "58", True, True, "套装级"),
    ("Panasonic", "Lumix G Vario 14-42mm f/3.5-5.6", 2010, "zoom", "14-42", "f/3.5-5.6", "28-84", "f/7-11", "0.30", 165, "52", True, False, "早期套头"),
    ("Panasonic", "Lumix G Vario 14-42mm f/3.5-5.6 II", 2013, "zoom", "14-42", "f/3.5-5.6", "28-84", "f/7-11", "0.20", 110, "46", True, False, ""),
    ("Panasonic", "Lumix G X Vario PZ 14-42mm f/3.5-5.6", 2011, "zoom", "14-42", "f/3.5-5.6", "28-84", "f/7-11", "0.20", 95, "37", True, False, "电动变焦"),
    ("Panasonic", "Lumix G Vario 14-45mm f/3.5-5.6", 2008, "zoom", "14-45", "f/3.5-5.6", "28-90", "f/7-11", "0.30", 195, "52", True, False, "初代套头"),
    ("Panasonic", "Lumix G Vario HD 14-140mm f/4-5.8", 2009, "zoom", "14-140", "f/4-5.8", "28-280", "f/8-12", "0.50", 460, "62", True, False, "早期高倍"),
    ("Panasonic", "Lumix G Vario 14-140mm f/3.5-5.6", 2013, "zoom", "14-140", "f/3.5-5.6", "28-280", "f/7-11", "0.30", 265, "58", True, False, "一代"),
    ("Panasonic", "Lumix G Vario 14-140mm f/3.5-5.6 II", 2019, "zoom", "14-140", "f/3.5-5.6", "28-280", "f/7-11", "0.30", 265, "58", True, True, ""),
    ("Panasonic", "Leica DG Vario-Summilux 25-50mm f/1.7", 2021, "zoom", "25-50", "f/1.7", "50-100", "f/3.4", "0.28", 654, "77", False, True, "恒定大光圈"),
    ("Panasonic", "Lumix G X Vario 35-100mm f/2.8", 2012, "zoom", "35-100", "f/2.8", "70-200", "f/5.6", "0.85", 360, "58", True, True, "一代"),
    ("Panasonic", "Lumix G X Vario 35-100mm f/2.8 II", 2017, "zoom", "35-100", "f/2.8", "70-200", "f/5.6", "0.85", 357, "58", True, True, ""),
    ("Panasonic", "Lumix G Vario 35-100mm f/4-5.6", 2014, "zoom", "35-100", "f/4-5.6", "70-200", "f/8-11", "0.90", 135, "46", True, False, "轻便中长焦"),
    ("Panasonic", "Lumix G Vario 45-150mm f/4-5.6", 2012, "zoom", "45-150", "f/4-5.6", "90-300", "f/8-11", "0.90", 200, "52", True, False, ""),
    ("Panasonic", "Lumix G X Vario PZ 45-175mm f/4-5.6", 2011, "zoom", "45-175", "f/4-5.6", "90-350", "f/8-11", "0.90", 210, "46", True, False, "电动变焦"),
    ("Panasonic", "Lumix G Vario 45-200mm f/4-5.6", 2008, "zoom", "45-200", "f/4-5.6", "90-400", "f/8-11", "1.00", 380, "52", True, False, "一代"),
    ("Panasonic", "Lumix G Vario 45-200mm f/4-5.6 II", 2017, "zoom", "45-200", "f/4-5.6", "90-400", "f/8-11", "1.00", 370, "52", True, True, ""),
    ("Panasonic", "Leica DG Vario-Elmarit 50-200mm f/2.8-4", 2018, "zoom", "50-200", "f/2.8-4", "100-400", "f/5.6-8", "0.75", 655, "67", True, True, ""),
    ("Panasonic", "Lumix G Vario 100-300mm f/4-5.6", 2010, "zoom", "100-300", "f/4-5.6", "200-600", "f/8-11", "1.50", 520, "67", True, False, "一代"),
    ("Panasonic", "Lumix G Vario 100-300mm f/4-5.6 II", 2017, "zoom", "100-300", "f/4-5.6", "200-600", "f/8-11", "1.50", 520, "67", True, True, ""),
    ("Panasonic", "Leica DG Vario-Elmar 100-400mm f/4-6.3", 2016, "zoom", "100-400", "f/4-6.3", "200-800", "f/8-13", "1.30", 985, "72", True, True, "一代"),
    ("Panasonic", "Leica DG Vario-Elmar 100-400mm f/4-6.3 II", 2023, "zoom", "100-400", "f/4-6.3", "200-800", "f/8-13", "1.30", 985, "72", True, True, "二代"),
    # ---- Olympus / OM primes ----
    ("Olympus/OM", "M.Zuiko 8mm f/1.8 Fisheye PRO", 2015, "prime", "8", "f/1.8", "16", "f/3.6", "0.12", 315, "—", False, True, "鱼眼 PRO"),
    ("Olympus/OM", "Body Cap 9mm f/8 Fisheye", 2014, "prime", "9", "f/8", "18", "f/16", "0.20", 30, "—", False, False, "机身盖镜头"),
    ("Olympus/OM", "M.Zuiko 12mm f/2", 2011, "prime", "12", "f/2", "24", "f/4", "0.20", 130, "46", False, False, ""),
    ("Olympus/OM", "Body Cap 15mm f/8", 2012, "prime", "15", "f/8", "30", "f/16", "0.30", 22, "—", False, False, "机身盖镜头"),
    ("Olympus/OM", "M.Zuiko 17mm f/2.8 Pancake", 2009, "prime", "17", "f/2.8", "34", "f/5.6", "0.20", 71, "37", False, False, "早期饼干"),
    ("Olympus/OM", "M.Zuiko 17mm f/1.8", 2012, "prime", "17", "f/1.8", "34", "f/3.6", "0.25", 120, "46", False, False, ""),
    ("Olympus/OM", "M.Zuiko 17mm f/1.2 PRO", 2017, "prime", "17", "f/1.2", "34", "f/2.4", "0.20", 390, "62", False, True, ""),
    ("Olympus/OM", "M.Zuiko 20mm f/1.4 PRO", 2021, "prime", "20", "f/1.4", "40", "f/2.8", "0.25", 247, "58", False, True, ""),
    ("Olympus/OM", "M.Zuiko 25mm f/1.8", 2014, "prime", "25", "f/1.8", "50", "f/3.6", "0.24", 136, "46", False, False, ""),
    ("Olympus/OM", "M.Zuiko 25mm f/1.2 PRO", 2016, "prime", "25", "f/1.2", "50", "f/2.4", "0.30", 410, "62", False, True, ""),
    ("Olympus/OM", "M.Zuiko 30mm f/3.5 Macro", 2016, "prime", "30", "f/3.5", "60", "f/7", "0.095", 128, "46", False, False, "1.25x 微距"),
    ("Olympus/OM", "M.Zuiko 45mm f/1.8", 2011, "prime", "45", "f/1.8", "90", "f/3.6", "0.50", 116, "37", False, False, ""),
    ("Olympus/OM", "M.Zuiko 45mm f/1.2 PRO", 2017, "prime", "45", "f/1.2", "90", "f/2.4", "0.50", 410, "62", False, True, ""),
    ("Olympus/OM", "M.Zuiko 60mm f/2.8 Macro", 2012, "prime", "60", "f/2.8", "120", "f/5.6", "0.19", 185, "46", False, True, "1:1 微距"),
    ("Olympus/OM", "M.Zuiko 75mm f/1.8", 2012, "prime", "75", "f/1.8", "150", "f/3.6", "0.84", 305, "58", False, False, ""),
    ("Olympus/OM", "M.Zuiko 90mm f/3.5 Macro IS PRO", 2023, "prime", "90", "f/3.5", "180", "f/7", "0.224", 453, "62", True, True, "2:1 微距"),
    ("Olympus/OM", "M.Zuiko 300mm f/4 IS PRO", 2016, "prime", "300", "f/4", "600", "f/8", "1.40", 1475, "77", True, True, ""),
    # ---- Olympus / OM zooms ----
    ("Olympus/OM", "M.Zuiko 7-14mm f/2.8 PRO", 2015, "zoom", "7-14", "f/2.8", "14-28", "f/5.6", "0.20", 534, "—", False, True, ""),
    ("Olympus/OM", "M.Zuiko 8-25mm f/4 PRO", 2021, "zoom", "8-25", "f/4", "16-50", "f/8", "0.23", 411, "72", False, True, ""),
    ("Olympus/OM", "M.Zuiko 9-18mm f/4-5.6", 2010, "zoom", "9-18", "f/4-5.6", "18-36", "f/8-11", "0.25", 155, "52", False, False, "一代"),
    ("Olympus/OM", "M.Zuiko 9-18mm f/4-5.6 II", 2024, "zoom", "9-18", "f/4-5.6", "18-36", "f/8-11", "0.25", 154, "52", False, False, "二代"),
    ("Olympus/OM", "M.Zuiko 12-40mm f/2.8 PRO", 2013, "zoom", "12-40", "f/2.8", "24-80", "f/5.6", "0.20", 382, "62", False, True, "一代"),
    ("Olympus/OM", "M.Zuiko 12-40mm f/2.8 PRO II", 2022, "zoom", "12-40", "f/2.8", "24-80", "f/5.6", "0.20", 382, "62", False, True, ""),
    ("Olympus/OM", "M.Zuiko 12-45mm f/4 PRO", 2020, "zoom", "12-45", "f/4", "24-90", "f/8", "0.12", 254, "58", False, True, ""),
    ("Olympus/OM", "M.Zuiko 12-50mm f/3.5-6.3 EZ", 2011, "zoom", "12-50", "f/3.5-6.3", "24-100", "f/7-13", "0.20", 211, "52", False, True, "电动/微距模式"),
    ("Olympus/OM", "M.Zuiko 12-100mm f/4 IS PRO", 2016, "zoom", "12-100", "f/4", "24-200", "f/8", "0.15", 561, "72", True, True, ""),
    ("Olympus/OM", "M.Zuiko 12-200mm f/3.5-6.3", 2019, "zoom", "12-200", "f/3.5-6.3", "24-400", "f/7-13", "0.22", 455, "72", False, True, "高倍变焦"),
    ("Olympus/OM", "M.Zuiko 14-42mm f/3.5-5.6", 2009, "zoom", "14-42", "f/3.5-5.6", "28-84", "f/7-11", "0.25", 150, "40.5", False, False, "初代套头"),
    ("Olympus/OM", "M.Zuiko 14-42mm f/3.5-5.6 II", 2010, "zoom", "14-42", "f/3.5-5.6", "28-84", "f/7-11", "0.25", 112, "37", False, False, ""),
    ("Olympus/OM", "M.Zuiko 14-42mm f/3.5-5.6 II R", 2011, "zoom", "14-42", "f/3.5-5.6", "28-84", "f/7-11", "0.25", 112, "37", False, False, ""),
    ("Olympus/OM", "M.Zuiko 14-42mm f/3.5-5.6 EZ", 2014, "zoom", "14-42", "f/3.5-5.6", "28-84", "f/7-11", "0.20", 91, "37", False, False, "电动饼干"),
    ("Olympus/OM", "M.Zuiko 14-150mm f/4-5.6", 2010, "zoom", "14-150", "f/4-5.6", "28-300", "f/8-11", "0.50", 280, "58", False, False, "一代"),
    ("Olympus/OM", "M.Zuiko 14-150mm f/4-5.6 II", 2015, "zoom", "14-150", "f/4-5.6", "28-300", "f/8-11", "0.50", 284, "58", False, True, ""),
    ("Olympus/OM", "M.Zuiko 40-150mm f/4-5.6", 2010, "zoom", "40-150", "f/4-5.6", "80-300", "f/8-11", "0.90", 190, "58", False, False, "一代"),
    ("Olympus/OM", "M.Zuiko 40-150mm f/4-5.6 R", 2011, "zoom", "40-150", "f/4-5.6", "80-300", "f/8-11", "0.90", 190, "58", False, False, ""),
    ("Olympus/OM", "M.Zuiko 40-150mm f/2.8 PRO", 2014, "zoom", "40-150", "f/2.8", "80-300", "f/5.6", "0.70", 760, "72", False, True, "不含脚架环约重"),
    ("Olympus/OM", "M.Zuiko 40-150mm f/4 PRO", 2022, "zoom", "40-150", "f/4", "80-300", "f/8", "0.70", 382, "62", False, True, ""),
    ("Olympus/OM", "M.Zuiko 75-300mm f/4.8-6.7", 2010, "zoom", "75-300", "f/4.8-6.7", "150-600", "f/10-13", "0.90", 430, "58", False, False, "一代"),
    ("Olympus/OM", "M.Zuiko 75-300mm f/4.8-6.7 II", 2013, "zoom", "75-300", "f/4.8-6.7", "150-600", "f/10-13", "0.90", 423, "58", False, False, ""),
    ("Olympus/OM", "M.Zuiko 100-400mm f/5-6.3 IS", 2020, "zoom", "100-400", "f/5-6.3", "200-800", "f/10-13", "1.30", 1120, "72", True, True, ""),
    ("Olympus/OM", "M.Zuiko 150-400mm f/4.5 TC1.25x IS PRO", 2020, "zoom", "150-400", "f/4.5", "300-800", "f/9", "1.30", 1875, "95", True, True, "内置 1.25x"),
    ("Olympus/OM", "M.Zuiko 50-200mm f/2.8 IS PRO", 2024, "zoom", "50-200", "f/2.8", "100-400", "f/5.6", "0.78", 1075, "72", True, True, "不含脚架环"),
]

HEADERS = [
    "brand", "name", "year", "type", "focal_mm", "max_aperture",
    "equiv_fl_mm", "equiv_bokeh", "mfd_m", "weight_g", "filter_mm",
    "ois", "weather_sealed", "notes",
]

# 个人已有镜头（对照 prompt.md / my-gear）；用于表格高亮
# (brand, 名称需包含的关键字)；同一焦段多代均高亮
OWNED_MATCHES = [
    ("Panasonic", "12-60mm f/3.5-5.6"),  # 套装级，不含 DG 12-60 f/2.8-4
    ("Panasonic", "12-32mm"),
    ("Panasonic", "45-200mm"),
    ("Panasonic", "14mm f/2.5"),
    ("Panasonic", "Summilux 25mm f/1.4"),  # DG 25/1.4，不含 25/1.7
]

# 第三方已有镜头（不在本文官方表内，文首单独列出）
OWNED_THIRD_PARTY = [
    "唯卓士 42.5mm f/1.7",
    "七工匠 35mm f/1.4（手动）",
    "星耀 10mm f/5.6（手动）",
    "七工匠 60mm f/2.8（微距）",
]


def is_owned(row) -> bool:
    brand, name = row[0], row[1]
    for b, key in OWNED_MATCHES:
        if brand == b and key.lower() in name.lower():
            return True
    return False


def write_csv(path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(HEADERS)
        for row in LENSES:
            brand, name, year, typ, fl, ap, efl, eb, mfd, wt, filt, ois, wr, notes = row
            w.writerow([
                brand, name, year, typ, fl, ap, efl, eb, mfd, wt, filt,
                "yes" if ois else "no", "yes" if wr else "no", notes,
            ])


def esc(s: str) -> str:
    return (
        s.replace("\\", "\\textbackslash{}")
        .replace("&", "\\&")
        .replace("%", "\\%")
        .replace("_", "\\_")
        .replace("#", "\\#")
    )


def yesno(v: bool) -> str:
    return "Y" if v else "—"


def fl_sort_key(row) -> float:
    fl = row[4]
    try:
        return float(fl.split("-")[0])
    except ValueError:
        return 999.0


def latex_table(rows, caption: str, label: str) -> str:
    lines = [
        f"\\subsection{{{esc(caption)}}}",
        f"\\label{{{label}}}",
        "\\begin{center}",
        "\\scriptsize",
        "\\setlength{\\tabcolsep}{2.8pt}",
        "\\begin{longtable}{@{}llp{2.8cm}cccccccp{2.0cm}@{}}",
        f"\\caption{{{esc(caption)}参数对照}}\\\\",
        "\\toprule",
        "品牌 & 镜头 & 年份 & 焦距 & 光圈 & 等效焦距 & 最近对焦 & 重量 & OIS & 防滴 & 备注 \\\\",
        "\\midrule",
        "\\endfirsthead",
        "\\multicolumn{11}{c}{\\tablename\\ \\thetable{}（续）}\\\\",
        "\\toprule",
        "品牌 & 镜头 & 年份 & 焦距 & 光圈 & 等效焦距 & 最近对焦 & 重量 & OIS & 防滴 & 备注 \\\\",
        "\\midrule",
        "\\endhead",
        "\\midrule",
        "\\multicolumn{11}{r}{续下页}\\\\",
        "\\endfoot",
        "\\bottomrule",
        "\\endlastfoot",
    ]
    for row in sorted(rows, key=fl_sort_key):
        brand, name, year, typ, fl, ap, efl, eb, mfd, wt, filt, ois, wr, notes = row
        short_brand = "Pana" if brand == "Panasonic" else "OM/Oly"
        short = name
        for p in ("Lumix G Vario ", "Lumix G X Vario ", "Lumix G ", "Leica DG ", "M.Zuiko "):
            short = short.replace(p, "")
        if is_owned(row):
            note = (notes + "；" if notes else "") + "已有"
            # 整行高亮 + 镜头名加粗
            lines.append("\\rowcolor{ownedrow}")
            lines.append(
                f"{short_brand} & \\textbf{{{esc(short)}}} & {year} & {esc(fl)} & {esc(ap)} & "
                f"{esc(efl)} & {esc(str(mfd))} & {wt} & {yesno(ois)} & {yesno(wr)} & "
                f"\\textbf{{{esc(note)}}} \\\\"
            )
        else:
            lines.append(
                f"{short_brand} & {esc(short)} & {year} & {esc(fl)} & {esc(ap)} & "
                f"{esc(efl)} & {esc(str(mfd))} & {wt} & {yesno(ois)} & {yesno(wr)} & {esc(notes)} \\\\"
            )
    lines += ["\\end{longtable}", "\\end{center}", ""]
    return "\n".join(lines)


def write_tex(path: Path) -> None:
    pana = [r for r in LENSES if r[0] == "Panasonic"]
    oly = [r for r in LENSES if r[0] == "Olympus/OM"]
    pana_p = [r for r in pana if r[3] == "prime"]
    pana_z = [r for r in pana if r[3] == "zoom"]
    oly_p = [r for r in oly if r[3] == "prime"]
    oly_z = [r for r in oly if r[3] == "zoom"]

    # Role comparison groups
    roles = {
        "超广变焦（约 7–18mm）": [
            r for r in LENSES
            if r[3] == "zoom" and float(str(r[4]).split("-")[0]) <= 9
        ],
        "标准变焦（约 12–60 / 12–45 一带）": [
            r for r in LENSES
            if r[3] == "zoom"
            and float(str(r[4]).split("-")[0]) in (12, 14)
            and float(str(r[4]).split("-")[-1]) <= 100
        ],
        "标准大光圈定焦（约 20–25mm）": [
            r for r in LENSES
            if r[3] == "prime" and str(r[4]) in ("20", "25")
        ],
        "人像定焦（约 42.5–45–75mm）": [
            r for r in LENSES
            if r[3] == "prime" and str(r[4]) in ("42.5", "45", "75")
        ],
        "中长焦 / 远摄变焦（远端 $\\geq$150mm）": [
            r for r in LENSES
            if r[3] == "zoom" and float(str(r[4]).split("-")[-1]) >= 150
        ],
    }

    body_roles = []
    for i, (title, rows) in enumerate(roles.items(), 1):
        body_roles.append(latex_table(rows, title, f"role-{i}"))

    content = r"""\documentclass[11pt,a4paper]{ctexart}

\usepackage{geometry}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage[table]{xcolor}
\usepackage{hyperref}
\usepackage{fancyhdr}
\usepackage{enumitem}

\geometry{left=1.8cm,right=1.8cm,top=2.2cm,bottom=2.2cm}
\hypersetup{colorlinks=true,linkcolor=black!70!blue}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{M4/3 松下 \& 奥林巴斯镜头参数对比}
\fancyhead[R]{\thepage}
\setlength{\headheight}{14.5pt}
\definecolor{ownedrow}{RGB}{255,236,179}

\title{\textbf{Micro Four Thirds 镜头参数对比}\\松下（Panasonic）与奥林巴斯 / OM System}
\author{原生卡口镜头汇编（不含第三方）}
\date{\today}

\begin{document}
\maketitle

\begin{abstract}
本文汇编松下与奥林巴斯（含 OM System）已发布的主流 Micro Four Thirds 原生镜头，按定焦 / 变焦分类列出焦距、最大光圈、等效全画幅焦距、最近对焦距离、重量、光学防抖（OIS）与防滴防尘等关键参数，并按常见购机角色做横向对比。数据以厂商标称与公开规格汇总为主，个别代际/地区差异可能存在；第三方镜头（Sigma、老蛙、唯卓士等）不在本文范围。
\end{abstract}

\tableofcontents
\newpage

\section{说明}
\begin{itemize}[leftmargin=1.6em]
  \item \textbf{等效焦距}：M4/3 裁切系数按 $\times 2$ 换算。
  \item \textbf{等效虚化光圈}：粗略按真实光圈 $\times 2$ 估计相对全画幅的景深观感（不改变实际进光量）。本长表为控宽未逐列展开，可在 CSV 中查看。
  \item \textbf{最近对焦}：单位米（m），变焦镜头通常取广角端或厂家标称最近值。
  \item \textbf{重量}：克（g），多为不含前后盖 / 遮光罩的标称重量。
  \item \textbf{OIS}：镜头光学防抖；奥巴多数依赖机身 IBIS。
  \item \textbf{防滴}：厂家宣称的防尘防滴（或更高）密封。
  \item \textbf{已有装备高亮}：浅黄底纹 + 加粗，备注含「已有」。同一型号多代（如 14/25mm f1.4、45--200）一并标出，便于对照。
  \item 完整机器可读数据见同目录 \texttt{pana\_oly\_m43\_lenses.csv}。
\end{itemize}

\subsection{个人已有镜头标注范围}
\noindent\textbf{本文表内已高亮（松下 / 奥巴原生）：}
\begin{itemize}[leftmargin=1.6em]
  \item Lumix 12--60mm f/3.5--5.6（套装级）
  \item Lumix 12--32mm f/3.5--5.6
  \item Lumix 45--200mm f/4--5.6（含一代 / 二代条目）
  \item Lumix 14mm f/2.5（含一代 / 二代条目）
  \item Lumix DG 25mm f/1.4（含一代 / 二代条目）
\end{itemize}

\noindent\textbf{已有但属第三方、不在本官方表内：}
\begin{itemize}[leftmargin=1.6em]
@@THIRD_PARTY@@
\end{itemize}

\noindent 收录统计：松下 @@N_PANA@@ 支；奥林巴斯 / OM @@N_OLY@@ 支；合计 @@N_ALL@@ 支；其中表内高亮已有约 @@N_OWNED@@ 条。

\section{松下镜头}
@@PANA_PRIMES@@
@@PANA_ZOOMS@@

\section{奥林巴斯 / OM System 镜头}
@@OLY_PRIMES@@
@@OLY_ZOOMS@@

\section{按拍摄角色横向对比}
@@ROLES@@

\section{选购速记（对照常见需求）}
\begin{center}
\begin{tabular}{llp{7.2cm}}
\toprule
需求 & 优先关注 & 备注 \\
\midrule
暗光超广 & Pana 9\,mm $f/1.7$；老蛙非本文 & 比 8--18 / 9--18 更快 \\
高端超广变焦 & DG 8--18；Oly 7--14 PRO / 8--25 PRO & 7--14 无滤镜螺纹 \\
一镜旅行 & DG 12--60；Oly 12--100 / 12--45 & 焦段 vs 画质 / 重量权衡 \\
恒定 $f/2.8$ 标准变焦 & 12--35（Pana）；12--40 PRO（Oly） & 经典 24--70/80 思路 \\
人像性价比 & Oly 45\,mm $f/1.8$；Pana 42.5\,mm $f/1.7$ & 轻便 \\
人像旗舰 & Nocticron 42.5；Oly 45\,mm $f/1.2$ PRO & 体积与价格跃升 \\
微距 & Oly 60\,mm；Pana 30\,mm / 45\,mm；OM 90\,mm & 90\,mm 可达 2:1 \\
鸟类 / 远摄 & 100--400；150--400 PRO；50--200 $f/2.8$ & 预算跨度极大 \\
\bottomrule
\end{tabular}
\end{center}

\section{与个人装备文档的关系}
个人现有装备评估与出行组合见上级目录 \texttt{my-gear/camera\_kit\_guide.pdf}。
本对比文档用于在松下 / 奥巴官方镜头池中做参数级筛选，不替代实拍画质评价。

\end{document}
"""
    owned_count = sum(1 for r in LENSES if is_owned(r))
    third_party_items = "\n".join(f"  \\item {esc(x)}" for x in OWNED_THIRD_PARTY)

    content = (
        content.replace("@@N_PANA@@", str(len(pana)))
        .replace("@@N_OLY@@", str(len(oly)))
        .replace("@@N_ALL@@", str(len(LENSES)))
        .replace("@@N_OWNED@@", str(owned_count))
        .replace("@@THIRD_PARTY@@", third_party_items)
        .replace("@@PANA_PRIMES@@", latex_table(pana_p, "松下定焦", "pana-primes"))
        .replace("@@PANA_ZOOMS@@", latex_table(pana_z, "松下变焦", "pana-zooms"))
        .replace("@@OLY_PRIMES@@", latex_table(oly_p, "奥林巴斯 / OM 定焦", "oly-primes"))
        .replace("@@OLY_ZOOMS@@", latex_table(oly_z, "奥林巴斯 / OM 变焦", "oly-zooms"))
        .replace("@@ROLES@@", "".join(body_roles))
    )
    path.write_text(content, encoding="utf-8")



def main() -> None:
    root = Path(__file__).resolve().parent
    write_csv(root / "pana_oly_m43_lenses.csv")
    write_tex(root / "m43_lens_comparison.tex")
    print(f"Wrote {len(LENSES)} lenses -> CSV + TeX in {root}")


if __name__ == "__main__":
    main()
