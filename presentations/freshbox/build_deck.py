#!/usr/bin/env python3
"""สร้างสไลด์นำเสนอแผนธุรกิจ FreshBox (8 สไลด์, 16:9) เป็นไฟล์ .pptx

ไฟล์ผลลัพธ์นำไป import เข้า Canva ได้โดยตรง:
    canva.com -> Create a design -> Import file

    python3 build_deck.py [output.pptx]
"""

import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

# ---------------------------------------------------------------- ธีมสี
# โทนสีอ้างอิงจาก Business Model Canvas เดิมของ FreshBox
GREEN_DARK = RGBColor(0x1B, 0x5E, 0x20)
GREEN_MID = RGBColor(0x4C, 0xA0, 0x4F)
GREEN_SOFT = RGBColor(0xE8, 0xF3, 0xE4)
GREEN_LINE = RGBColor(0xB8, 0xD8, 0xB0)
ORANGE = RGBColor(0xEF, 0x7C, 0x1F)
ORANGE_SOFT = RGBColor(0xFD, 0xF0, 0xE3)
INK = RGBColor(0x22, 0x2B, 0x24)
INK_SOFT = RGBColor(0x5A, 0x66, 0x5C)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CARD_BG = RGBColor(0xF7, 0xFB, 0xF5)

FONT = "Sarabun"  # ฟอนต์ไทยมาตรฐาน มีให้เลือกใน Canva

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
MARGIN = Inches(0.7)
BODY_W = SLIDE_W - 2 * MARGIN


# ------------------------------------------------------------- ตัวช่วย
def textbox(slide, left, top, width, height):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    return tf


def style(run, size, color=INK, bold=False, font=FONT):
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = font


def para(tf, text, size, color=INK, bold=False, space_after=0, space_before=0,
         align=PP_ALIGN.LEFT, line_spacing=1.25, first=False):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.line_spacing = line_spacing
    p.space_after = Pt(space_after)
    p.space_before = Pt(space_before)
    style(p.add_run(), size, color, bold)
    p.runs[0].text = text
    return p


def rect(slide, left, top, width, height, fill, line=None, radius=None,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    sh = slide.shapes.add_shape(shape, left, top, width, height)
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(1.25)
    sh.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    sh.text_frame.word_wrap = True
    return sh


def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def page_header(slide, kicker, title, accent=GREEN_MID):
    """แถบหัวสไลด์: เส้นสีสั้น + kicker + หัวข้อใหญ่

    kicker กับ title อยู่คนละกล่อง กันบรรทัดชนกันเวลาฟอนต์ไทยสูงกว่าปกติ
    """
    rect(slide, MARGIN, Inches(0.5), Inches(0.13), Inches(0.95), accent,
         radius=0.5)
    left = MARGIN + Inches(0.34)
    width = BODY_W - Inches(0.34)

    tf = textbox(slide, left, Inches(0.5), width, Inches(0.3))
    para(tf, kicker, 12.5, accent, bold=True, first=True, line_spacing=1.0)

    tf = textbox(slide, left, Inches(0.86), width, Inches(0.62))
    para(tf, title, 30, GREEN_DARK, bold=True, first=True, line_spacing=1.05)


def bullet_card(slide, left, top, width, height, lines, size=13.5,
                fill=CARD_BG, line=GREEN_LINE, gap=7, pad=Inches(0.3)):
    """การ์ดพร้อมหัวข้อย่อยแบบจุด"""
    rect(slide, left, top, width, height, fill, line, radius=0.08)
    tf = textbox(slide, left + pad, top + pad, width - 2 * pad, height - 2 * pad)
    for i, text in enumerate(lines):
        para(tf, "•  " + text, size, INK, space_after=gap, first=(i == 0),
             line_spacing=1.2)
    return tf


def footer(slide, n):
    tf = textbox(slide, SLIDE_W - Inches(1.5), SLIDE_H - Inches(0.55),
                 Inches(0.8), Inches(0.3))
    para(tf, f"{n} / 8", 10.5, INK_SOFT, first=True, align=PP_ALIGN.RIGHT)


def placeholder(slide, left, top, width, height, text):
    """กล่องเว้นว่างให้ผู้นำเสนอเติมข้อมูลจริง"""
    sh = rect(slide, left, top, width, height, ORANGE_SOFT, ORANGE, radius=0.08)
    sh.line.dash_style = 4  # เส้นประ
    tf = textbox(slide, left + Inches(0.24), top + Inches(0.16),
                 width - Inches(0.48), height - Inches(0.32))
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para(tf, text, 12, ORANGE, bold=True, first=True, line_spacing=1.2)


# ------------------------------------------------------------- สไลด์ 1
def slide_title(prs):
    slide = blank(prs)
    rect(slide, 0, 0, SLIDE_W, SLIDE_H, GREEN_DARK, shape=MSO_SHAPE.RECTANGLE)
    # แถบสีเน้นมุมซ้าย
    rect(slide, 0, 0, Inches(0.3), SLIDE_H, GREEN_MID, shape=MSO_SHAPE.RECTANGLE)

    tf = textbox(slide, Inches(1.05), Inches(1.25), Inches(9.0), Inches(0.35))
    para(tf, "แผนธุรกิจ", 15, GREEN_LINE, bold=True, first=True, line_spacing=1.0)

    tf = textbox(slide, Inches(1.05), Inches(1.7), Inches(9.0), Inches(1.1))
    para(tf, "FreshBox", 62, WHITE, bold=True, first=True, line_spacing=1.0)

    tf = textbox(slide, Inches(1.05), Inches(2.92), Inches(9.0), Inches(1.1))
    para(tf, "อิ่มคุ้ม ลดขยะ ช่วยโลกในทุกมื้อ", 25, ORANGE, bold=True,
         first=True, line_spacing=1.2)
    para(tf, "แพลตฟอร์มขายอาหารส่วนเกินจากร้านค้า ลด 40–70% ผ่าน LINE OA",
         15.5, GREEN_LINE, space_before=12, line_spacing=1.3)

    # คุณค่า 3 ทาง
    pillars = [
        ("ผู้บริโภค", "จ่ายถูกลง 40–70%"),
        ("ร้านค้า", "ลดของทิ้ง ได้เงินคืน"),
        ("สิ่งแวดล้อม", "ลดขยะอาหาร"),
    ]
    card_w = Inches(3.4)
    gap = Inches(0.3)
    left = Inches(1.05)
    top = Inches(4.55)
    for i, (head, sub) in enumerate(pillars):
        x = left + i * (card_w + gap)
        rect(slide, x, top, card_w, Inches(1.15), GREEN_MID, radius=0.12)
        t = textbox(slide, x + Inches(0.28), top + Inches(0.22),
                    card_w - Inches(0.56), Inches(0.8))
        para(t, head, 15, WHITE, bold=True, first=True, line_spacing=1.05)
        para(t, sub, 12.5, GREEN_SOFT, space_before=2, line_spacing=1.15)

    t = textbox(slide, Inches(1.05), Inches(6.35), Inches(8.0), Inches(0.6))
    para(t, "ชื่อผู้นำเสนอ  ·  ชั้นเรียน  ·  วันที่", 13, GREEN_LINE,
         first=True, line_spacing=1.2)
    return slide


# ------------------------------------------------------------- สไลด์ 2
def slide_model(prs):
    slide = blank(prs)
    page_header(slide, "BUSINESS MODEL CANVAS", "โมเดลธุรกิจ")

    blocks = [
        ("ลูกค้า", ["นักเรียน นักศึกษา คนวัยทำงาน",
                    "คนที่เน้นประหยัดและสิ่งแวดล้อม"]),
        ("พันธมิตร", ["ร้านอาหาร คาเฟ่ เบเกอรี",
                      "โรงแรม ร้านสะดวกซื้อ บริษัทขนส่ง"]),
        ("กิจกรรมหลัก", ["คัดคุณภาพ ลงรายการสินค้า",
                         "จัดการคำสั่งซื้อ ประสานรับ–ส่ง"]),
        ("ช่องทาง", ["LINE OA · Facebook · TikTok",
                     "Instagram · จุดรับหน้าร้าน"]),
        ("รายได้", ["ค่าธรรมเนียมต่อออร์เดอร์ · ค่าสมาชิกรายเดือน",
                    "ค่าโฆษณา · ค่าจัดส่ง"]),
        ("ต้นทุน", ["พัฒนาระบบ · การตลาด",
                    "พนักงานและขนส่ง · บรรจุภัณฑ์"]),
    ]

    cols = 3
    gap = Inches(0.28)
    card_w = (BODY_W - (cols - 1) * gap) / cols
    card_h = Inches(1.8)
    top0 = Inches(2.25)

    for i, (head, lines) in enumerate(blocks):
        r, c = divmod(i, cols)
        x = MARGIN + c * (card_w + gap)
        y = top0 + r * (card_h + gap)
        rect(slide, x, y, card_w, card_h, CARD_BG, GREEN_LINE, radius=0.09)
        # แถบสีหัวการ์ด
        rect(slide, x, y, card_w, Inches(0.52), GREEN_MID, radius=0.32)
        rect(slide, x, y + Inches(0.26), card_w, Inches(0.26), GREEN_MID,
             shape=MSO_SHAPE.RECTANGLE)
        t = textbox(slide, x + Inches(0.26), y + Inches(0.13),
                    card_w - Inches(0.52), Inches(0.3))
        para(t, head, 14.5, WHITE, bold=True, first=True, line_spacing=1.0)

        t = textbox(slide, x + Inches(0.26), y + Inches(0.76),
                    card_w - Inches(0.52), card_h - Inches(1.0))
        for j, line in enumerate(lines):
            para(t, line, 13, INK, space_after=6, first=(j == 0),
                 line_spacing=1.3)

    footer(slide, 2)
    return slide


# ----------------------------------------------------- สไลด์ 3–5 (เหตุผล)
def slide_reason(prs, number, kicker, title, headline, points, note, page):
    slide = blank(prs)
    page_header(slide, kicker, title)

    top = Inches(2.1)
    card_h = Inches(3.15)

    # เลขข้อใหญ่ด้านซ้าย
    badge = Inches(1.6)
    rect(slide, MARGIN, top, badge, badge, GREEN_DARK, radius=0.14)
    t = textbox(slide, MARGIN, top + Inches(0.28), badge, Inches(1.1))
    para(t, str(number), 58, WHITE, bold=True, first=True,
         align=PP_ALIGN.CENTER, line_spacing=1.0)

    t = textbox(slide, MARGIN, top + badge + Inches(0.3), Inches(2.2),
                Inches(1.3))
    para(t, headline, 15.5, GREEN_DARK, bold=True, first=True, line_spacing=1.3)

    left = MARGIN + Inches(2.55)
    width = SLIDE_W - left - MARGIN
    bullet_card(slide, left, top, width, card_h, points, size=16, gap=14,
                pad=Inches(0.36))

    placeholder(slide, left, top + card_h + Inches(0.32), width, Inches(0.8),
                note)
    footer(slide, page)
    return slide


# ------------------------------------------------------------- สไลด์ 6
def slide_pros_cons(prs):
    slide = blank(prs)
    page_header(slide, "SWOT", "ข้อดี ข้อเสีย และวิธีรับมือ")

    top = Inches(1.95)
    height = Inches(4.75)
    gap = Inches(0.32)
    col_w = (BODY_W - gap) / 2

    pros = [
        "ลงทุนต่ำ ไม่ต้องมีสต๊อกและครัวเป็นของตัวเอง",
        "ใช้ LINE OA ที่คนไทยใช้อยู่แล้ว ไม่ต้องทำแอป",
        "ได้ประโยชน์ทั้งผู้ซื้อ ร้านค้า สิ่งแวดล้อม จึงบอกต่อง่าย",
        "รายได้ 4 ทาง ไม่พึ่งแหล่งเดียว",
        "เป็นแพลตฟอร์มตัวกลาง ขยายพื้นที่ได้เร็ว",
    ]
    cons = [
        ("ของเหลือไม่แน่นอน", "แจ้งสต็อกแบบเรียลไทม์ + จองล่วงหน้า"),
        ("เสี่ยงความปลอดภัยอาหาร", "เกณฑ์คัดกรอง ระบุเวลาผลิต อบรมร้านค้า"),
        ("กำไรต่อออร์เดอร์ต่ำ", "โฟกัสพื้นที่หนาแน่นก่อนขยาย"),
        ("ต้องมีร้านและผู้ซื้อพร้อมกัน", "เปิดทีละย่าน อัดโปรช่วงแรก"),
        ("คู่แข่งลอกง่าย", "สัญญาพันธมิตร สะสมแต้ม แบรนด์"),
    ]

    # ---- คอลัมน์ซ้าย: ข้อดี
    x = MARGIN
    rect(slide, x, top, col_w, height, GREEN_SOFT, GREEN_LINE, radius=0.06)
    rect(slide, x, top, col_w, Inches(0.62), GREEN_DARK, radius=0.28)
    rect(slide, x, top + Inches(0.31), col_w, Inches(0.31), GREEN_DARK,
         shape=MSO_SHAPE.RECTANGLE)
    t = textbox(slide, x + Inches(0.3), top + Inches(0.17), col_w - Inches(0.6),
                Inches(0.35))
    para(t, "ข้อดี", 16, WHITE, bold=True, first=True, line_spacing=1.0)

    t = textbox(slide, x + Inches(0.3), top + Inches(0.92), col_w - Inches(0.6),
                height - Inches(1.25))
    for i, line in enumerate(pros):
        para(t, "•  " + line, 15, INK, space_after=20, first=(i == 0),
             line_spacing=1.3)

    # ---- คอลัมน์ขวา: ข้อเสีย → วิธีรับมือ
    x = MARGIN + col_w + gap
    rect(slide, x, top, col_w, height, ORANGE_SOFT, ORANGE, radius=0.06)
    rect(slide, x, top, col_w, Inches(0.62), ORANGE, radius=0.28)
    rect(slide, x, top + Inches(0.31), col_w, Inches(0.31), ORANGE,
         shape=MSO_SHAPE.RECTANGLE)
    t = textbox(slide, x + Inches(0.3), top + Inches(0.17), col_w - Inches(0.6),
                Inches(0.35))
    para(t, "ข้อเสีย และวิธีรับมือ", 16, WHITE, bold=True, first=True,
         line_spacing=1.0)

    # ปัญหาบรรทัดบน (ตัวหนา) วิธีรับมือบรรทัดล่าง — เลี่ยงสัญลักษณ์ลูกศร
    # ที่ฟอนต์ไทยบางตัวไม่มี glyph
    t = textbox(slide, x + Inches(0.3), top + Inches(0.92), col_w - Inches(0.6),
                height - Inches(1.25))
    first = True
    for problem, fix in cons:
        para(t, "•  " + problem, 14.5, INK, bold=True, space_after=2,
             first=first, line_spacing=1.25)
        para(t, "     รับมือ: " + fix, 13.5, INK_SOFT, space_after=13,
             line_spacing=1.25)
        first = False

    footer(slide, 6)
    return slide


# ------------------------------------------------------------- สไลด์ 7
def slide_plan(prs):
    slide = blank(prs)
    page_header(slide, "ROADMAP", "แผนการดำเนินงาน 18 เดือน")

    phases = [
        ("เดือน 0–1", "เตรียม",
         ["สำรวจย่านเป้าหมาย", "วางเกณฑ์คุณภาพอาหาร",
          "ตั้ง LINE OA และระบบชำระเงิน"]),
        ("เดือน 2–3", "นำร่อง",
         ["ร้านพันธมิตร 10–20 ร้าน", "ขายจริง เก็บผลตอบรับ",
          "ปรับขั้นตอนรับ–ส่งสินค้า"]),
        ("เดือน 4–9", "ขยายในพื้นที่เดิม",
         ["เพิ่มเป็น 50–80 ร้าน", "เปิดสะสมแต้ม เพิ่มจัดส่ง",
          "ตลาด TikTok, Facebook"]),
        ("เดือน 10–18", "ขยายผล",
         ["เพิ่มสมาชิกและโฆษณา", "จับมือโรงแรม ร้านสะดวกซื้อ",
          "ขยายย่านใหม่"]),
    ]

    gap = Inches(0.26)
    col_w = (BODY_W - 3 * gap) / 4
    top = Inches(2.15)
    card_h = Inches(3.6)

    # เส้นไทม์ไลน์พาดตลอดแนว
    rect(slide, MARGIN + Inches(0.2), top + Inches(0.63),
         BODY_W - Inches(0.4), Inches(0.06), GREEN_LINE,
         shape=MSO_SHAPE.RECTANGLE)

    for i, (period, name, items) in enumerate(phases):
        x = MARGIN + i * (col_w + gap)
        rect(slide, x, top + Inches(0.95), col_w, card_h - Inches(0.95),
             CARD_BG, GREEN_LINE, radius=0.09)

        # ป้ายช่วงเวลา + จุดบนไทม์ไลน์
        rect(slide, x, top, col_w, Inches(0.52), GREEN_DARK, radius=0.3)
        t = textbox(slide, x, top + Inches(0.13), col_w, Inches(0.3))
        para(t, period, 13.5, WHITE, bold=True, first=True,
             align=PP_ALIGN.CENTER, line_spacing=1.0)

        dot = Inches(0.3)
        rect(slide, x + col_w / 2 - dot / 2, top + Inches(0.51), dot, dot,
             ORANGE, shape=MSO_SHAPE.OVAL)

        t = textbox(slide, x + Inches(0.24), top + Inches(1.14),
                    col_w - Inches(0.48), Inches(0.4))
        para(t, name, 15, GREEN_DARK, bold=True, first=True, line_spacing=1.05)

        t = textbox(slide, x + Inches(0.24), top + Inches(1.68),
                    col_w - Inches(0.48), card_h - Inches(1.95))
        for j, item in enumerate(items):
            para(t, "•  " + item, 13, INK, space_after=11, first=(j == 0),
                 line_spacing=1.28)

    # แถบตัวชี้วัด
    kpi_top = top + card_h + Inches(0.24)
    rect(slide, MARGIN, kpi_top, BODY_W, Inches(0.78), GREEN_SOFT,
         GREEN_LINE, radius=0.16)
    t = textbox(slide, MARGIN + Inches(0.32), kpi_top + Inches(0.2),
                BODY_W - Inches(0.64), Inches(0.4))
    p = t.paragraphs[0]
    p.line_spacing = 1.1
    r = p.add_run()
    r.text = "ตัวชี้วัด:  "
    style(r, 13.5, GREEN_DARK, bold=True)
    r = p.add_run()
    r.text = ("จำนวนร้านที่ขายซ้ำ  ·  ออร์เดอร์ต่อวัน  ·  "
              "อัตราซื้อซ้ำ  ·  จุดคุ้มทุนต่อพื้นที่")
    style(r, 13.5, INK)

    footer(slide, 7)
    return slide


# ------------------------------------------------------------- สไลด์ 8
def slide_outcome(prs):
    slide = blank(prs)
    page_header(slide, "EXPECTED OUTCOME", "ผลที่คาดหวัง และก้าวต่อไป")

    t = textbox(slide, MARGIN + Inches(0.34), Inches(1.62),
                BODY_W - Inches(0.34), Inches(0.3))
    para(t, "เป้าภายใน 18 เดือน — เป็นเป้าหมาย ปรับตามข้อมูลจริง", 12.5,
         INK_SOFT, first=True, line_spacing=1.0)

    cards = [
        ("ธุรกิจ", ["ร้านพันธมิตร 200+ ร้าน", "คุ้มทุนในพื้นที่แรก"]),
        ("ลูกค้า", ["ผู้ใช้ประจำหลักหมื่นราย",
                    "ประหยัดค่าอาหาร 40–70% ต่อมื้อ"]),
        ("ร้านค้า", ["รายได้เพิ่มจากของที่เดิมทิ้ง",
                     "ต้นทุนกำจัดขยะลดลง"]),
        ("สิ่งแวดล้อม", ["ลดอาหารเหลือทิ้งหลายสิบตัน",
                         "ลดก๊าซเรือนกระจก"]),
    ]

    gap = Inches(0.26)
    col_w = (BODY_W - 3 * gap) / 4
    top = Inches(2.1)
    card_h = Inches(2.2)

    for i, (head, lines) in enumerate(cards):
        x = MARGIN + i * (col_w + gap)
        rect(slide, x, top, col_w, card_h, CARD_BG, GREEN_LINE, radius=0.1)
        rect(slide, x + Inches(0.24), top + Inches(0.26), Inches(0.5),
             Inches(0.09), ORANGE, radius=0.5)
        t = textbox(slide, x + Inches(0.24), top + Inches(0.55),
                    col_w - Inches(0.48), Inches(0.35))
        para(t, head, 15.5, GREEN_DARK, bold=True, first=True, line_spacing=1.0)
        t = textbox(slide, x + Inches(0.24), top + Inches(1.05),
                    col_w - Inches(0.48), card_h - Inches(1.3))
        for j, line in enumerate(lines):
            para(t, line, 12.5, INK, space_after=7, first=(j == 0),
                 line_spacing=1.25)

    # แถบล่าง: ก้าวต่อไป / สิ่งที่ขอ
    bar_top = top + card_h + Inches(0.34)
    bar_h = Inches(1.55)
    col2_w = (BODY_W - gap) / 2

    rect(slide, MARGIN, bar_top, col2_w, bar_h, GREEN_DARK, radius=0.12)
    t = textbox(slide, MARGIN + Inches(0.32), bar_top + Inches(0.26),
                col2_w - Inches(0.64), bar_h - Inches(0.52))
    para(t, "ก้าวต่อไป", 15, ORANGE, bold=True, first=True, line_spacing=1.0)
    para(t, "หาร้านนำร่อง  ·  ทดสอบระบบจริง  ·  วัดผลก่อนขยาย", 14,
         WHITE, space_before=8, line_spacing=1.3)

    x = MARGIN + col2_w + gap
    rect(slide, x, bar_top, col2_w, bar_h, ORANGE, radius=0.12)
    t = textbox(slide, x + Inches(0.32), bar_top + Inches(0.26),
                col2_w - Inches(0.64), bar_h - Inches(0.52))
    para(t, "สิ่งที่ขอ", 15, GREEN_DARK, bold=True, first=True, line_spacing=1.0)
    para(t, "เงินทุนตั้งต้น  ·  พันธมิตรร้านค้า  ·  ที่ปรึกษาด้านความปลอดภัยอาหาร",
         14, WHITE, space_before=8, line_spacing=1.3)

    footer(slide, 8)
    return slide


# -------------------------------------------------------------- ประกอบร่าง
def build(path):
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    slide_title(prs)
    slide_model(prs)

    slide_reason(
        prs, 1, "เหตุผลที่ 1", "ของดีถูกทิ้งทุกวัน",
        "มีของเหลือจริงทุกวัน",
        ["ร้านอาหาร เบเกอรี โรงแรม เหลืออาหารทุกวันตอนปิดร้าน",
         "ยังกินได้ แต่ขายไม่ทันจึงถูกทิ้ง",
         "ทิ้งแล้วเสียทั้งค่าวัตถุดิบ ค่าแรง และค่ากำจัดขยะ",
         "ขยะอาหารในหลุมฝังกลบปล่อยก๊าซมีเทน",
         "FreshBox = ขายรอบสุดท้ายแทนการทิ้ง"],
        "เว้นไว้เติม: สถิติขยะอาหารของไทย + แหล่งอ้างอิง", 3)

    slide_reason(
        prs, 2, "เหตุผลที่ 2", "ผู้บริโภคงบจำกัด",
        "มีคนอยากซื้อจริง",
        ["นักเรียน นักศึกษา คนวัยทำงาน มีงบค่าอาหารต่อวันจำกัด",
         "ส่วนลด 40–70% คือเหตุผลที่ชัดเจนพอให้ตัดสินใจซื้อ",
         "ยอมรับอาหารใกล้หมดเวลาขาย ถ้าคุณภาพยังดี",
         "คนรุ่นใหม่ให้คุณค่ากับความยั่งยืน ซื้อแล้วรู้สึกดี"],
        "เว้นไว้เติม: ผลสำรวจกลุ่มเป้าหมายที่เก็บเอง", 4)

    slide_reason(
        prs, 3, "เหตุผลที่ 3", "ร้านค้าอยากลดขาดทุน",
        "เปลี่ยนต้นทุนจมเป็นรายได้",
        ["ของเหลือ = ต้นทุนที่จ่ายไปแล้วและสูญเปล่า",
         "ขายผ่าน FreshBox ได้เงินคืนบางส่วน ไม่กระทบราคาปกติหน้าร้าน",
         "ลดค่ากำจัดขยะ",
         "ได้ลูกค้าใหม่เข้าร้าน และภาพลักษณ์ด้านสิ่งแวดล้อม",
         "เข้าร่วมฟรี ไม่มีค่าติดตั้ง จ่ายเมื่อขายได้เท่านั้น"],
        "เว้นไว้เติม: ผลสัมภาษณ์ร้านค้าที่คุยไว้", 5)

    slide_pros_cons(prs)
    slide_plan(prs)
    slide_outcome(prs)

    prs.save(path)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "FreshBox-Business-Plan.pptx"
    print("saved:", build(out))
