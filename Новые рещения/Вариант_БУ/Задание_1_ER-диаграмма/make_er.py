# -*- coding: utf-8 -*-
"""Генерация ER-диаграммы (3НФ): SVG/HTML в авторском оформлении."""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'ER-диаграмма.html')

W, H = 1660, 1160
DY = 0

entities = {
    'units': dict(title='units — единицы измерения', x=30, y=30, w=300, fields=[
        ('id', 'INTEGER', 'PK'), ('name', 'TEXT', '')]),
    'items': dict(title='items — номенклатура', x=30, y=180, w=330, fields=[
        ('id', 'INTEGER', 'PK'), ('code', 'TEXT', ''), ('name', 'TEXT', ''),
        ('item_type', 'TEXT', ''), ('unit_id', 'INTEGER', 'FK'), ('production_code', 'TEXT', '')]),
    'prices': dict(title='prices — цены', x=30, y=500, w=300, fields=[
        ('id', 'INTEGER', 'PK'), ('item_id', 'INTEGER', 'FK'), ('price', 'REAL', ''),
        ('currency', 'TEXT', ''), ('valid_from', 'TEXT', '')]),
    'spec': dict(title='product_specifications — спецификация', x=410, y=30, w=370, fields=[
        ('id', 'INTEGER', 'PK'), ('product_id', 'INTEGER', 'FK'), ('line_type', 'TEXT', ''),
        ('component_id', 'INTEGER', 'FK'), ('quantity', 'REAL', ''), ('unit_id', 'INTEGER', 'FK'),
        ('norm_time', 'REAL', '')]),
    'counterparties': dict(title='counterparties — контрагенты', x=410, y=360, w=350, fields=[
        ('id', 'INTEGER', 'PK'), ('external_id', 'TEXT', ''), ('name', 'TEXT', ''),
        ('inn', 'TEXT', ''), ('address', 'TEXT', ''), ('phone', 'TEXT', ''), ('type', 'TEXT', '')]),
    'customer_orders': dict(title='customer_orders — заказы покупателей', x=410, y=690, w=350, fields=[
        ('id', 'INTEGER', 'PK'), ('number', 'TEXT', ''), ('order_date', 'TEXT', ''),
        ('executor_id', 'INTEGER', 'FK'), ('customer_id', 'INTEGER', 'FK'), ('total_amount', 'REAL', '')]),
    'production_orders': dict(title='production_orders — заказы на производство', x=830, y=30, w=360, fields=[
        ('id', 'INTEGER', 'PK'), ('number', 'TEXT', ''), ('launch_date', 'TEXT', ''),
        ('division', 'TEXT', ''), ('product_id', 'INTEGER', 'FK'), ('quantity', 'REAL', ''),
        ('unit_id', 'INTEGER', 'FK')]),
    'production_order_materials': dict(title='production_order_materials — потребность в материалах', x=830, y=340, w=360, fields=[
        ('id', 'INTEGER', 'PK'), ('production_order_id', 'INTEGER', 'FK'), ('item_id', 'INTEGER', 'FK'),
        ('quantity', 'REAL', ''), ('unit_id', 'INTEGER', 'FK')]),
    'production_order_operations': dict(title='production_order_operations — операции', x=830, y=600, w=360, fields=[
        ('id', 'INTEGER', 'PK'), ('production_order_id', 'INTEGER', 'FK'), ('operation_id', 'INTEGER', 'FK'),
        ('quantity', 'REAL', ''), ('unit_id', 'INTEGER', 'FK')]),
    'customer_order_items': dict(title='customer_order_items — позиции заказа', x=1260, y=690, w=350, fields=[
        ('id', 'INTEGER', 'PK'), ('order_id', 'INTEGER', 'FK'), ('item_id', 'INTEGER', 'FK'),
        ('quantity', 'REAL', ''), ('price', 'REAL', ''), ('discount', 'REAL', ''), ('amount', 'REAL', '')]),
}

HEADER_H = 42
ROW_H = 26
PAD = 8

# Положение карточек в три колонки
POS = {
    'units':                       dict(x=40,   y=140, w=390, tone='warm'),
    'items':                       dict(x=40,   y=290, w=390, tone='warm'),
    'prices':                      dict(x=40,   y=550, w=390, tone='warm'),
    'counterparties':              dict(x=40,   y=790, w=390, tone='warm'),
    'spec':                        dict(x=540,  y=140, w=410, tone='teal'),
    'customer_orders':             dict(x=540,  y=440, w=410, tone='teal'),
    'production_orders':           dict(x=540,  y=710, w=410, tone='teal'),
    'production_order_materials':  dict(x=1040, y=140, w=420, tone='teal'),
    'production_order_operations': dict(x=1040, y=380, w=420, tone='teal'),
    'customer_order_items':        dict(x=1040, y=620, w=420, tone='teal'),
}


def box_h(e):
    return HEADER_H + len(e['fields']) * ROW_H + PAD


# (a, b, подпись, пунктир, точки маршрута, точка подписи)
rels = [
    ('units', 'items', '1:N', False,
     [(235, 244), (235, 290)], (235, 267)),
    ('units', 'spec', '1:N', False,
     [(430, 190), (475, 190), (475, 165), (540, 165)], (452, 190)),
    ('items', 'prices', '1:N', False,
     [(235, 498), (235, 550)], (235, 524)),
    ('items', 'spec', '1:N (product_id)', False,
     [(430, 340), (490, 340), (490, 200), (540, 200)], (485, 340)),
    ('items', 'spec', '1:N (component_id)', False,
     [(430, 372), (505, 372), (505, 232), (540, 232)], (485, 372)),
    ('counterparties', 'customer_orders', '1:N', False,
     [(430, 900), (475, 900), (475, 520), (540, 520)], (452, 900)),
    ('customer_orders', 'customer_order_items', '1:N', False,
     [(950, 545), (995, 545), (995, 790), (1040, 790)], (972, 545)),
    ('items', 'customer_order_items', '1:N', False,
     [(430, 470), (480, 470), (480, 1080), (1510, 1080), (1510, 790), (1460, 790)], (455, 470)),
    ('items', 'production_orders', '1:N', False,
     [(430, 410), (495, 410), (495, 995), (720, 995), (720, 944)], (462, 410)),
    ('items', 'production_order_materials', '1:N', False,
     [(430, 305), (475, 305), (475, 405), (985, 405), (985, 190), (1040, 190)], (452, 305)),
    ('items', 'production_order_operations', '1:N', False,
     [(430, 480), (505, 480), (505, 680), (1005, 680), (1005, 470), (1040, 470)], (467, 480)),
    ('production_orders', 'production_order_materials', '1:N', False,
     [(950, 760), (1010, 760), (1010, 240), (1040, 240)], (980, 760)),
    ('production_orders', 'production_order_operations', '1:N', False,
     [(950, 880), (1020, 880), (1020, 500), (1040, 500)], (985, 880)),
    # Связи по единицам измерения (пунктир, янтарный)
    ('units', 'production_orders', '1:N', True,
     [(40, 165), (14, 165), (14, 1060), (670, 1060), (670, 944)], (330, 1060)),
    ('units', 'production_order_materials', '1:N', True,
     [(90, 140), (90, 128), (1120, 128), (1120, 140)], (620, 128)),
    ('units', 'production_order_operations', '1:N', True,
     [(120, 140), (120, 116), (1510, 116), (1510, 470), (1460, 470)], (920, 116)),
]


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def build_svg():
    svg = []
    svg.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, H, W, H))
    svg.append('<defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
               '<circle cx="2" cy="2" r="0.8" fill="#d6d3c9"/></pattern></defs>')
    svg.append('<rect width="%d" height="%d" fill="#faf6ee"/>' % (W, H))
    svg.append('<rect width="%d" height="%d" fill="url(#dots)"/>' % (W, H))
    # Верхняя плашка
    svg.append('<rect x="30" y="24" width="1600" height="74" rx="12" fill="#14532d"/>')
    svg.append('<rect x="30" y="24" width="9" height="74" rx="4" fill="#f59e0b"/>')
    svg.append('<text x="58" y="58" font-family="DejaVu Serif, Georgia, serif" font-size="24" font-weight="700" fill="#ffffff">ER-диаграмма ИС учёта заказов (3НФ)</text>')
    svg.append('<text x="58" y="82" font-family="DejaVu Sans, Arial" font-size="12" fill="#d1fae5">КИМ 09.02.07-5-2027, вариант БУ, задание 1 · PK — первичный ключ, FK — внешний ключ, 1:N — связь «один ко многим»</text>')

    # Связи (под карточками)
    for a, b, label, dashed, pts, lab in rels:
        d = 'M ' + ' L '.join('%d %d' % (x, y) for x, y in pts)
        color = '#b45309' if dashed else '#0f766e'
        da = ' stroke-dasharray="6,4"' if dashed else ''
        sw = '1.4' if dashed else '2.0'
        svg.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (d, color, sw, da))
        for x, y in (pts[0], pts[-1]):
            svg.append('<circle cx="%d" cy="%d" r="3.6" fill="%s"/>' % (x, y, color))
        lw = 6.0 * len(label) + 8
        lx, ly = lab
        svg.append('<rect x="%.1f" y="%.1f" width="%d" height="17" rx="8" fill="%s" stroke="%s" stroke-width="0.8"/>'
                   % (lx - lw / 2.0, ly - 12, lw, '#faf6ee' if dashed else '#fef3c7', '#d6d3d1' if dashed else '#d97706'))
        svg.append('<text x="%.1f" y="%.1f" font-family="DejaVu Sans, Arial" font-size="%s" font-weight="700" fill="%s" text-anchor="middle">%s</text>'
                   % (lx, ly, '8.8' if len(label) > 10 else '9.5', '#78716c' if dashed else '#92400e', esc(label)))

    # Карточки сущностей
    for key, e in entities.items():
        p = POS[key]
        x, y, w, tone = p['x'], p['y'], p['w'], p['tone']
        h = box_h(e)
        accent = '#b45309' if tone == 'warm' else '#0f766e'
        head_bg = '#fef3c7' if tone == 'warm' else '#ecfdf5'
        head_fg = '#92400e' if tone == 'warm' else '#134e4a'
        svg.append('<g>')
        svg.append('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="#ffffff" stroke="%s" stroke-width="1.3"/>' % (x, y, w, h, accent))
        svg.append('<path d="M %d %d h %d a 10 10 0 0 1 10 10 v %d h -%d z" fill="%s"/>' % (x, y, w, HEADER_H - 10, w, head_bg))
        svg.append('<rect x="%d" y="%d" width="6" height="%d" rx="3" fill="%s"/>' % (x, y, h, accent))
        svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="12.5" font-weight="700" fill="%s">%s</text>' % (x + 16, y + 26, head_fg, esc(e['title'])))
        svg.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#e2e8f0" stroke-width="1"/>' % (x + 6, y + HEADER_H, x + w, y + HEADER_H))
        for i, (name, typ, k) in enumerate(e['fields']):
            fy = y + HEADER_H + i * ROW_H
            if i % 2 == 1:
                svg.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#f8faf9"/>' % (x + 6, fy, w - 6, ROW_H))
            svg.append('<text x="%d" y="%d" font-family="DejaVu Sans Mono, Consolas, monospace" font-size="11.5" font-weight="%s" fill="#1f2937">%s</text>' % (x + 16, fy + 17, '700' if k else '400', esc(name)))
            svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="10" fill="#64748b">%s</text>' % (x + 168, fy + 17, esc(typ)))
            if k:
                badge_bg = '#fee2e2' if k == 'PK' else '#dcfce7'
                badge_fg = '#991b1b' if k == 'PK' else '#166534'
                bx = x + w - 40
                svg.append('<rect x="%d" y="%d" width="32" height="16" rx="8" fill="%s"/>' % (bx, fy + 5, badge_bg))
                svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="9" font-weight="700" fill="%s" text-anchor="middle">%s</text>' % (bx + 16, fy + 16.5, badge_fg, k))
        svg.append('</g>')

    # Легенда
    lx, ly = 1040, 900
    svg.append('<rect x="%d" y="%d" width="420" height="96" rx="10" fill="#ffffff" stroke="#0f766e" stroke-width="1.3"/>' % (lx, ly))
    svg.append('<rect x="%d" y="%d" width="6" height="96" rx="3" fill="#0f766e"/>' % (lx, ly))
    svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="12" font-weight="700" fill="#134e4a">Обозначения</text>' % (lx + 18, ly + 26))
    svg.append('<rect x="%d" y="%d" width="32" height="16" rx="8" fill="#fee2e2"/>' % (lx + 18, ly + 38))
    svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="10.5" fill="#991b1b">PK — первичный ключ</text>' % (lx + 58, ly + 50))
    svg.append('<rect x="%d" y="%d" width="32" height="16" rx="8" fill="#dcfce7"/>' % (lx + 226, ly + 38))
    svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="10.5" fill="#166534">FK — внешний ключ</text>' % (lx + 266, ly + 50))
    svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="10" fill="#64748b">Серые пунктирные линии — связи по единицам измерения.</text>' % (lx + 18, ly + 80))
    svg.append('</svg>')
    return svg


html = """<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8">
<title>ER-диаграмма — КИМ 09.02.07-5-2027</title>
<style>
@page {{ size: A3 landscape; margin: 8mm; }}
body {{ margin: 0; background: #faf6ee; }}
svg {{ width: 100%; height: auto; display: block; }}
</style></head><body>
""" + '\n'.join(build_svg()) + """
</body></html>"""

with open(OUT, 'w', encoding='utf-8') as f:
    f.write(html)
print('СОЗДАНО:', OUT)
