#!/usr/bin/env python3
"""
Generate vertical (9:16) social-media graphics about lens-mount ecosystems.
Witty copy + denser classic-lens menus. Pillow + Unsplash (no AIGC).
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUT = ROOT / "output"
W, H = 1080, 1920

INK = (18, 18, 20)
CREAM = (245, 240, 232)
MUTED = (168, 162, 152)
GOLD = (212, 168, 75)
TEAL = (47, 125, 140)
CORAL = (196, 92, 54)
FOREST = (55, 120, 85)
WINE = (150, 58, 58)
FUJI = (91, 124, 58)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\simsun.ttc",
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size=size, index=0)
        except OSError:
            continue
    return ImageFont.load_default()


def load_photo(name: str) -> Image.Image:
    return Image.open(ASSETS / name).convert("RGB")


def cover(img: Image.Image, tw: int, th: int) -> Image.Image:
    iw, ih = img.size
    scale = max(tw / iw, th / ih)
    nw, nh = int(iw * scale), int(ih * scale)
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return img.crop((left, top, left + tw, top + th))


def darken(img: Image.Image, factor: float = 0.45) -> Image.Image:
    return ImageEnhance.Brightness(img).enhance(factor)


def gradient_scrim(size: tuple[int, int], top_a: int = 160, bot_a: int = 230) -> Image.Image:
    w, h = size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for y in range(h):
        t = y / max(h - 1, 1)
        a = int(top_a + (bot_a - top_a) * (t**1.15))
        draw.line([(0, y), (w, y)], fill=(0, 0, 0, a))
    return overlay


def base_from_photo(photo_name: str, brightness: float = 0.42) -> Image.Image:
    bg = darken(cover(load_photo(photo_name), W, H), brightness)
    canvas = bg.convert("RGBA")
    return Image.alpha_composite(canvas, gradient_scrim((W, H)))


def solid_base(color: tuple[int, int, int] = INK) -> Image.Image:
    return Image.new("RGBA", (W, H), color + (255,))


def rounded_rect(draw, xy, radius, fill, outline=None, width=1) -> None:
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def text_width(draw, text, fnt) -> int:
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def wrap_text(draw, text, fnt, max_w) -> list[str]:
    lines: list[str] = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
            continue
        cur = ""
        for ch in para:
            trial = cur + ch
            if text_width(draw, trial, fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = ch
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, text, xy, fnt, fill, max_w, line_gap=10) -> int:
    x, y = xy
    for line in wrap_text(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + line_gap
    return y


def footer(draw, tag: str = "卡口生态 · 摄影器材研究") -> None:
    draw.text((64, H - 90), tag, font=font(28), fill=MUTED)
    draw.text((64, H - 52), "笑着看完 · 认真做功课", font=font(24), fill=(110, 105, 98))


def badge(draw, text, xy, color=GOLD) -> None:
    fnt = font(26, bold=True)
    pad_x, pad_y = 22, 12
    tw = text_width(draw, text, fnt)
    x, y = xy
    rounded_rect(draw, (x, y, x + tw + pad_x * 2, y + fnt.size + pad_y * 2), 28, color + (230,))
    draw.text((x + pad_x, y + pad_y - 2), text, font=fnt, fill=INK)


def bar_chart(draw, origin, size, items, max_val=None) -> None:
    ox, oy = origin
    bw, bh = size
    gap = 22
    n = len(items)
    row_h = (bh - gap * (n - 1)) // n
    mv = max_val or max(v for _, v, _ in items)
    label_f = font(30, bold=True)
    val_f = font(28)
    for i, (label, val, color) in enumerate(items):
        y = oy + i * (row_h + gap)
        draw.text((ox, y), label, font=label_f, fill=CREAM)
        track_y = y + 42
        track_h = max(28, row_h - 52)
        rounded_rect(draw, (ox, track_y, ox + bw, track_y + track_h), 14, (255, 255, 255, 28))
        bar_w = int(bw * (val / mv))
        rounded_rect(draw, (ox, track_y, ox + max(bar_w, 18), track_y + track_h), 14, color + (255,))
        draw.text((ox + bw + 16, track_y + 2), f"{int(val)}", font=val_f, fill=CREAM)


def mount_menu_card(badge_text, title, subtitle, color, photo, dishes) -> Image.Image:
    img = base_from_photo(photo, 0.28)
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, badge_text, (64, 70), color)
    draw_wrapped(draw, title, (64, 160), font(52, True), CREAM, 940, 4)
    draw_wrapped(draw, subtitle, (64, 290), font(28), MUTED, 920, 8)

    y = 390
    row_h = 138
    for name, joke in dishes[:8]:
        rounded_rect(
            draw,
            (52, y, W - 52, y + row_h),
            20,
            (0, 0, 0, 155),
            outline=color + (120,),
            width=2,
        )
        draw.text((84, y + 18), name, font=font(30, True), fill=color)
        draw.text((84, y + 72), joke, font=font(26), fill=CREAM)
        y += row_h + 14
    footer(draw)
    return img


# ----- cards -----

def card_cover() -> Image.Image:
    img = base_from_photo("lens_bokeh.jpg", 0.28)
    vignette = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vignette)
    for i in range(220):
        a = int(180 * (1 - i / 220) ** 2)
        vd.rectangle((i, i, W - i, H - i), outline=(0, 0, 0, a))
    img = Image.alpha_composite(img, vignette)
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, "系列封面 · 吐槽向", (64, 150), GOLD)
    y = draw_wrapped(draw, "卡口生态", (64, 300), font(92, True), CREAM, 950)
    y = draw_wrapped(draw, "吐槽图鉴", (64, y + 8), font(92, True), GOLD, 950)
    y = draw_wrapped(
        draw,
        "谁菜单最长 · 谁外卖最多 · 谁私房菜最贵\n再附赠：六大卡口经典镜头点菜单",
        (64, y + 40),
        font(34),
        CREAM,
        920,
        12,
    )
    rounded_rect(draw, (64, y + 70, 560, y + 175), 28, GOLD + (230,))
    draw.text((96, y + 100), "共 15 张 · 建议连滑", font=font(36, True), fill=INK)
    footer(draw, "关注我：器材研究，带点笑点")
    return img


def card_hook() -> Image.Image:
    img = base_from_photo("camera_desk.jpg", 0.38)
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, "01 / 劝退式开场", (64, 120))
    y = draw_wrapped(draw, "别急着买机身", (64, 230), font(64, True), CREAM, 920, 8)
    y = draw_wrapped(draw, "你先问问卡口", (64, y + 12), font(72, True), GOLD, 920, 8)
    draw_wrapped(
        draw,
        "机身像手机：三年就想换。\n镜头像家具：搬家都舍不得扔。\n\n选错卡口 = 以后每次剁手都多一道心理阴影。",
        (64, y + 40),
        font(36),
        CREAM,
        900,
        12,
    )
    boxes = [
        ("索尼 E", "菜单太长会纠结", TEAL),
        ("富士 X", "魔法头+外卖卷", FUJI),
        ("佳能 RF", "本家香·外卖少", WINE),
    ]
    by = H - 400
    for i, (t, s, c) in enumerate(boxes):
        x0 = 56 + i * 330
        rounded_rect(draw, (x0, by, x0 + 310, by + 170), 24, (0, 0, 0, 145), outline=c + (180,), width=2)
        draw.text((x0 + 22, by + 32), t, font=font(32, True), fill=c)
        draw.text((x0 + 22, by + 92), s, font=font(26), fill=CREAM)
    footer(draw)
    return img


def card_ranking() -> Image.Image:
    img = solid_base((22, 24, 28))
    strip = darken(cover(load_photo("lens_bokeh.jpg"), W, 720), 0.55).convert("RGBA")
    img.paste(strip, (0, 0))
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    top.paste(gradient_scrim((W, 720), 40, 255), (0, 0))
    img = Image.alpha_composite(img, top)
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, "02 / 排行榜八卦", (64, 80), GOLD)
    draw_wrapped(draw, "镜头数量\n撕逼现场", (64, 170), font(64, True), CREAM, 950, 4)
    draw_wrapped(draw, "广义总目录（含第三方）· 约 2026", (64, 360), font(30), MUTED, 900)
    items = [
        ("索尼 E", 363, TEAL),
        ("L 卡口*", 184, GOLD),
        ("尼康 Z", 181, CORAL),
        ("富士 X", 149, FUJI),
        ("M4/3", 130, FOREST),
        ("佳能 RF", 104, WINE),
    ]
    bar_chart(draw, (64, 430), (780, 920), items, max_val=380)
    draw.text((64, 1400), "* L：宽口径列表代理值，别较真到个位数", font=font(24), fill=MUTED)
    draw_wrapped(
        draw,
        "索尼断层第一。富士约 150，夹在 Z 与 M4/3 之间——\n本家中等，外卖把总池抬上去了。",
        (64, 1460),
        font(30),
        CREAM,
        920,
        10,
    )
    footer(draw)
    return img


def card_third_party() -> Image.Image:
    img = base_from_photo("lens_flat.jpg", 0.32)
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, "03 / 外卖指数", (64, 100), TEAL)
    draw_wrapped(draw, "第三方镜头", (64, 200), font(64, True), CREAM, 920)
    draw_wrapped(draw, "= 卡口的外卖开通率", (64, 290), font(46, True), GOLD, 920)
    stats = [
        ("索尼 E", "≈80%", "24h 营业，啥都能点", TEAL),
        ("尼康 Z", "≈77%", "最近新开了很多档口", CORAL),
        ("富士 X", "≈70%", "魔法厨房 + 外卖狂飙", FUJI),
        ("佳能 RF", "≈56%", "本家私房菜为主", WINE),
        ("M4/3", "≈37%", "自家厨房够用了", FOREST),
    ]
    y = 400
    for name, pct, tip, color in stats:
        rounded_rect(draw, (64, y, W - 64, y + 175), 24, (0, 0, 0, 150))
        draw.text((96, y + 28), name, font=font(32, True), fill=color)
        draw.text((96, y + 95), tip, font=font(28), fill=MUTED)
        draw.text((W - 320, y + 45), pct, font=font(52, True), fill=CREAM)
        y += 190
    draw_wrapped(
        draw,
        "钱包薄？选外卖多的卡口。\n钱包厚且恋爱脑？本家私房菜也行。",
        (64, y + 4),
        font(32, True),
        GOLD,
        900,
        10,
    )
    footer(draw)
    return img


def card_classics_index() -> Image.Image:
    img = solid_base((16, 17, 20))
    hero = darken(cover(load_photo("studio_gear.jpg"), W, 560), 0.5).convert("RGBA")
    img.paste(hero, (0, 0))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.paste(gradient_scrim((W, 560), 60, 255), (0, 0))
    img = Image.alpha_composite(img, layer)
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, "04 / 点菜指南", (64, 70))
    draw_wrapped(draw, "六大卡口\n经典镜头菜单", (64, 150), font(56, True), CREAM, 950, 4)
    draw_wrapped(draw, "后面 6 张：每卡口 8 道「镇店菜」+ 毒舌备注", (64, 330), font(28), MUTED, 900)
    rows = [
        ("索尼 E", "选择困难症套餐", TEAL),
        ("尼康 Z", "冷静狠人套餐", CORAL),
        ("佳能 RF", "本家私房菜", WINE),
        ("富士 X", "色彩魔法套餐", FUJI),
        ("M4/3", "轻装刺客套餐", FOREST),
        ("L 卡口", "三家拼桌套餐", GOLD),
    ]
    y = 420
    for name, joke, color in rows:
        rounded_rect(draw, (56, y, W - 56, y + 155), 22, (32, 34, 38, 245), outline=color + (160,), width=2)
        draw.ellipse((88, y + 58, 120, y + 90), fill=color)
        draw.text((156, y + 28), name, font=font(34, True), fill=color)
        draw.text((156, y + 88), joke, font=font(30), fill=CREAM)
        y += 168
    draw.text((64, y + 4), "经典 ≠ 唯一最优，但够你吹一年。", font=font(26), fill=MUTED)
    footer(draw)
    return img


def card_sony() -> Image.Image:
    return mount_menu_card(
        "05 / 索尼点菜单",
        "索尼 E：选择困难症友好",
        "本家旗舰 + 第三方卷王，菜单长到需要翻页",
        TEAL,
        "camera_desk.jpg",
        [
            ("24–70 GM II", "当代卷王本尊，谁跟它对打谁心虚"),
            ("16–35 / 70–200 GM II", "风景与活动的左右护法"),
            ("35 / 50 / 85 GM", "街拍到人像，一条龙安排"),
            ("55/1.8 ZA", "老钱味小标头，情怀税交得心甘情愿"),
            ("Tamron 28–75 G2", "穷人也配拥有 f/2.8（真香警告）"),
            ("Sigma 24–70 / 85 Art", "第三方里最会「装本家」的那位"),
            ("20/1.8 G · 135/1.8 GM", "超广清醒剂 + 中长焦暴力美学"),
            ("Batis / Loxia", "想手动对焦装文艺？门口在这边"),
        ],
    )


def card_nikon() -> Image.Image:
    return mount_menu_card(
        "06 / 尼康点菜单",
        "尼康 Z：冷静却狠",
        "S 线不喧哗，长焦一出来全场安静",
        CORAL,
        "studio_gear.jpg",
        [
            ("50/1.8 S · 35/1.8 S", "平价款打出旗舰脸，尼康最阴的一集"),
            ("85/1.8 S · 20/1.8 S", "人像与星空，两个方向都能装"),
            ("14–24 / 24–70 / 70–200 S", "三剑客：锐到让人怀疑人生"),
            ("400/4.5 VR S", "轻量大炮，肩膀说谢谢"),
            ("600/6.3 · 800/6.3 PF", "野鸟人的「平民超视距」"),
            ("26/2.8 · 40/2", "挂机饼干，出门像没带相机"),
            ("50/1.2 S · 85/1.2 S", "预算充足时的最终形态"),
            ("FTZ + 老 F 头", "衣柜里的古董也能继续打工"),
        ],
    )


def card_canon() -> Image.Image:
    return mount_menu_card(
        "07 / 佳能点菜单",
        "佳能 RF：本家私房菜",
        "菜单不长，但每道都像主厨签名",
        WINE,
        "lens_flat.jpg",
        [
            ("28–70/2 L", "恒定 f/2 变焦，隔壁都看呆了"),
            ("15–35 / 24–70 / 70–200 L", "正经三剑客，短镜筒 70–200 很能打"),
            ("50/1.2 L · 85/1.2 L", "虚化到背景蒸发，钱包也蒸发"),
            ("50/1.8 STM", "平民标头：便宜、出片、别嫌弃"),
            ("35/1.8 Macro · 16/2.8", "小广角与超广，甜品级入门"),
            ("100–500 L", "野鸟变焦万金油"),
            ("600/11 · 800/11", "穷人之超长焦：光圈慢，但够得着"),
            ("24–105/2.8 L Z", "创作者一镜走天下的梦想具象化"),
        ],
    )


def card_fuji() -> Image.Image:
    return mount_menu_card(
        "08 / 富士点菜单",
        "富士 X：色彩魔法",
        "本家有味道，外卖最近卷到离谱（不含 GF）",
        FUJI,
        "lens_bokeh.jpg",
        [
            ("XF 35/1.4", "街拍圣经，直出党的图腾柱"),
            ("XF 23/1.4 · 23/2", "人文广角两档：贵的香，便宜的香"),
            ("XF 56/1.2 · 50/1.0", "人像虚化：一个狠，一个更狠"),
            ("XF 16–55 / 50–140 f/2.8", "APS-C 正经工作镜，出门不丢人"),
            ("XF 27 · 18–55 · XC 15–45", "挂机小糖：轻到像没带镜头"),
            ("XF 8 · 10–24 · 70–300", "超广夸张到长焦劝退"),
            ("Sigma 18–50", "第三方标准变焦，本家都心虚"),
            ("Viltrox 13/23/56/75", "性价比把本家按在地上摩擦"),
        ],
    )


def card_m43() -> Image.Image:
    return mount_menu_card(
        "09 / M4/3 点菜单",
        "M4/3：轻装刺客",
        "体积小、等效长、二手盘深到像清仓",
        FOREST,
        "street_night.jpg",
        [
            ("12–40 / 40–150 PRO", "旅行双镜：等效 24–300，还不压肩"),
            ("12–35 / 35–100 f/2.8", "松下侧双剑客，视频党常驻"),
            ("75/1.8", "小而美传奇，背出去像在炫耀审美"),
            ("25/1.2 · 45/1.2 PRO", "等效 50/90，大光圈不讲武德"),
            ("42.5/1.2 · 25/1.4 徕卡 DG", "松下–徕卡人像与标头双璧"),
            ("8–18 · 9/1.7", "白天构图自由 / 夜里又广又亮"),
            ("20/1.7 · 45/1.8", "饼干与入门人像，入坑神器"),
            ("10–25/1.7", "恒定大光圈变焦，重量劝退胆小鬼"),
        ],
    )


def card_lmount() -> Image.Image:
    return mount_menu_card(
        "10 / L 卡口点菜单",
        "L 卡口：三家拼桌",
        "徕卡请客、松下做饭、Sigma 疯狂上菜",
        GOLD,
        "camera_vintage.jpg",
        [
            ("Sigma 24–70 Art", "准本家变焦，E/L 双平台打工皇帝"),
            ("Sigma 35/1.2 Art", "联盟门面：大、沉、贵、香"),
            ("Sigma 85 Art · I 系列 35/50", "人像猛药 + 金属小定焦美学"),
            ("Sigma 45/2.8 Contemporary", "小而精，像会穿搭的标头"),
            ("S Pro 50/1.4 · 24–70/2.8", "松下本家：视频友好不翻车"),
            ("S 20–60 · 18–40", "套机头里的清醒剂，真能用"),
            ("APO-Summicron-SL 系列", "钱包检测仪（徕卡从不装穷）"),
            ("Vario-Elmarit-SL 变焦", "想体面旅行？准备好信用卡"),
        ],
    )


def card_persona() -> Image.Image:
    img = base_from_photo("street_night.jpg", 0.3)
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, "11 / 人格测试", (64, 90), CORAL)
    draw_wrapped(draw, "你是哪种\n器材人格？", (64, 180), font(58, True), CREAM, 920, 4)
    tips = [
        ("选择困难但爱比价", "索尼 E（菜单长，折扣也长）", TEAL),
        ("直出党 + 爱街拍", "富士 X（魔法头会勾魂）", FUJI),
        ("想跨品牌还不想换头", "L 卡口（三家拼桌最香）", GOLD),
        ("背包已经很重了", "M4/3（肩膀会给你点赞）", FOREST),
        ("周末只想拍鸟", "尼康 Z（长焦剧本拉满）", CORAL),
        ("衣柜里全是红圈 EF", "佳能 RF（转接续命，别折腾）", WINE),
    ]
    y = 360
    for need, ans, color in tips:
        rounded_rect(draw, (56, y, W - 56, y + 160), 22, (0, 0, 0, 155))
        draw.text((88, y + 24), need, font=font(28), fill=MUTED)
        draw.text((88, y + 82), ans, font=font(32, True), fill=color)
        y += 175
    draw_wrapped(draw, "测完别骂我——骂卡口去。", (64, y + 4), font(30, True), GOLD, 900)
    footer(draw)
    return img


def card_myth() -> Image.Image:
    img = base_from_photo("camera_vintage.jpg", 0.35)
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, "12 / 迷思粉碎机", (64, 110), WINE)
    draw_wrapped(draw, "大底 ≠ 更多镜头", (64, 220), font(58, True), CREAM, 920)
    draw_wrapped(
        draw,
        "传感器大小决定虚化与暗光，\n不决定「店里有没有货」。\n索尼镜头多，靠的是把门打开；\n富士 APS-C 也能卷到 150 支。",
        (64, 340),
        font(36),
        CREAM,
        920,
        12,
    )
    myths = [
        ("迷思", "全画幅卡口一定镜头最多"),
        ("事实", "开放协议 > 画幅面积"),
        ("迷思", "本家多 = 选择就多"),
        ("事实", "没外卖时，中端价位会断粮"),
    ]
    y = 760
    for kind, text in myths:
        color = CORAL if kind == "迷思" else TEAL
        rounded_rect(draw, (64, y, W - 64, y + 155), 24, (0, 0, 0, 150))
        draw.text((96, y + 28), kind, font=font(28, True), fill=color)
        draw.text((96, y + 82), text, font=font(34), fill=CREAM)
        y += 185
    footer(draw)
    return img


def card_age() -> Image.Image:
    img = solid_base((20, 21, 24))
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, "13 / 同龄人比较", (64, 90), FOREST)
    draw_wrapped(draw, "年龄相近\n谁发育更好？", (64, 180), font(60, True), CREAM, 950, 4)
    draw_wrapped(
        draw,
        "RF / Z / L 约 8 岁；富士约 15 岁。\n结果：有人开连锁，有人开精品小馆。",
        (64, 380),
        font(32),
        MUTED,
        920,
        10,
    )
    panel = (64, 560, W - 64, 1420)
    rounded_rect(draw, panel, 32, (30, 32, 36, 255))
    ax0, ay0, ax1, ay1 = 160, 1300, 920, 680
    draw.line([(ax0, ay0), (ax1, ay0)], fill=MUTED, width=3)
    draw.line([(ax0, ay0), (ax0, ay1)], fill=MUTED, width=3)
    draw.text((ax1 - 100, ay0 + 24), "年龄→", font=font(26), fill=MUTED)
    draw.text((ax0 - 10, ay1 - 36), "镜头↑", font=font(26), fill=MUTED)

    def px(age, count):
        return (
            int(ax0 + (age - 5) / 15 * (ax1 - ax0)),
            int(ay0 - (count - 80) / 320 * (ay0 - ay1)),
        )

    for name, age, count, color in [
        ("索尼", 16, 363, TEAL),
        ("M4/3", 18, 130, FOREST),
        ("富士", 15, 149, FUJI),
        ("Z", 8, 181, CORAL),
        ("RF", 8, 104, WINE),
        ("L", 8, 184, GOLD),
    ]:
        x, y = px(age, count)
        draw.ellipse((x - 20, y - 20, x + 20, y + 20), fill=color)
        draw.text((x + 26, y - 16), f"{name} {count}", font=font(26, True), fill=CREAM)

    draw_wrapped(
        draw,
        "富士年纪不小，总池约 150：本家中等，外卖抬轿。\n索尼是早读班卷王，RF 仍是精致矮个。",
        (64, 1460),
        font(30),
        CREAM,
        920,
        10,
    )
    footer(draw)
    return img


def card_outro() -> Image.Image:
    img = base_from_photo("camera_desk.jpg", 0.33)
    draw = ImageDraw.Draw(img, "RGBA")
    badge(draw, "彩蛋 / 收工", (64, 160), GOLD)
    y = draw_wrapped(draw, "看完还纠结？", (64, 280), font(64, True), CREAM, 920)
    y = draw_wrapped(draw, "正常。", (64, y + 16), font(72, True), GOLD, 920)
    draw_wrapped(
        draw,
        "器材选型本来就没有标准答案。\n有答案的只有两句：\n\n1）先想清楚你拍什么\n2）别为「也许会用到」掏空钱包",
        (64, y + 50),
        font(36),
        CREAM,
        900,
        12,
    )
    rounded_rect(draw, (64, 1280, W - 64, 1520), 28, (0, 0, 0, 150), outline=GOLD + (160,), width=2)
    draw.text((96, 1340), "完整数据与图表 →", font=font(32), fill=MUTED)
    draw.text((96, 1410), "仓库 mount-ecosystem PDF", font=font(40, True), fill=GOLD)
    footer(draw, "点赞收藏比纠结有用")
    return img


def save(img: Image.Image, name: str) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    img.convert("RGB").save(path, "PNG", optimize=True)
    print(f"wrote {path.name} ({path.stat().st_size // 1024} KB)")
    return path


def main() -> None:
    for old in OUT.glob("*.png"):
        old.unlink()

    cards = [
        ("01_series_cover.png", card_cover),
        ("02_hook_choose_mount.png", card_hook),
        ("03_ranking_lens_count.png", card_ranking),
        ("04_third_party.png", card_third_party),
        ("05_classics_index.png", card_classics_index),
        ("06_menu_sony.png", card_sony),
        ("07_menu_nikon.png", card_nikon),
        ("08_menu_canon.png", card_canon),
        ("09_menu_fuji.png", card_fuji),
        ("10_menu_m43.png", card_m43),
        ("11_menu_lmount.png", card_lmount),
        ("12_decision_persona.png", card_persona),
        ("13_myth_busting.png", card_myth),
        ("14_age_vs_count.png", card_age),
        ("15_outro.png", card_outro),
    ]
    for name, fn in cards:
        save(fn(), name)
    print(f"\nDone. {len(cards)} images in {OUT}")


if __name__ == "__main__":
    main()
