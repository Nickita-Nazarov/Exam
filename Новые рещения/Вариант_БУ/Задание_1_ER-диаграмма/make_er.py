# -*- coding: utf-8 -*-
"""Построение схемы данных (3НФ) в формате SVG/HTML."""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'ER-диаграмма.html')

TITLE = 'Схема данных ИС заказов и производства (3НФ)'
SUBTITLE = 'КИМ 09.02.07-5-2027 · вариант БУ · задание 1 · PK — первичный ключ, FK — внешний ключ, 1:N — связь «один ко многим»'
LEGEND = ('Условные обозначения', 'PK — первичный ключ', 'FK — внешний ключ',
          'Пунктирные линии — ссылки на справочник мер.')

W, H = 1660, 1160
DY = 0

entities = {
    'dict_measure': dict(title='dict_measure — справочник мер', x=40, y=140, w=390, tone='warm', fields=[
        ('id_dict_measure', 'INT', 'PK'), ('title', 'STR', '')
    ]),
    'dict_nomenclature': dict(title='dict_nomenclature — справочник позиций', x=40, y=290, w=390, tone='warm', fields=[
        ('id_dict_nomenclature', 'INT', 'PK'), ('unit_id', 'INT', 'FK'), ('sku', 'STR', ''),
        ('title', 'STR', ''), ('mfg_code', 'STR', ''), ('kind', 'STR', '')
    ]),
    'reg_price': dict(title='reg_price — реестр расценок', x=40, y=550, w=390, tone='warm', fields=[
        ('id_reg_price', 'INT', 'PK'), ('item_id', 'INT', 'FK'), ('effective_date', 'STR', ''),
        ('curr_code', 'STR', ''), ('unit_price', 'NUM', '')
    ]),
    'spec_product': dict(title='spec_product — состав изделия', x=540, y=140, w=410, tone='teal', fields=[
        ('id_spec_product', 'INT', 'PK'), ('product_id', 'INT', 'FK'), ('component_id', 'INT', 'FK'),
        ('unit_id', 'INT', 'FK'), ('time_norm', 'NUM', ''), ('qty', 'NUM', ''),
        ('spec_kind', 'STR', '')
    ]),
    'dict_partner': dict(title='dict_partner — реестр контрагентов', x=40, y=790, w=390, tone='warm', fields=[
        ('id_dict_partner', 'INT', 'PK'), ('tax_number', 'STR', ''), ('title', 'STR', ''),
        ('partner_kind', 'STR', ''), ('addr', 'STR', ''), ('tel', 'STR', ''),
        ('source_key', 'STR', '')
    ]),
    'doc_customer_order': dict(title='doc_customer_order — заказы клиентов', x=540, y=440, w=410, tone='teal', fields=[
        ('id_doc_customer_order', 'INT', 'PK'), ('executor_id', 'INT', 'FK'), ('customer_id', 'INT', 'FK'),
        ('doc_no', 'STR', ''), ('doc_sum', 'NUM', ''), ('doc_date', 'STR', '')
    ]),
    'doc_manufacture_order': dict(title='doc_manufacture_order — заказы в цех', x=540, y=710, w=410, tone='teal', fields=[
        ('id_doc_manufacture_order', 'INT', 'PK'), ('product_id', 'INT', 'FK'), ('unit_id', 'INT', 'FK'),
        ('start_date', 'STR', ''), ('doc_no', 'STR', ''), ('qty', 'NUM', ''),
        ('department', 'STR', '')
    ]),
    'doc_manufacture_material': dict(title='doc_manufacture_material — расход сырья', x=1040, y=140, w=420, tone='teal', fields=[
        ('id_doc_manufacture_material', 'INT', 'PK'), ('production_order_id', 'INT', 'FK'), ('item_id', 'INT', 'FK'),
        ('unit_id', 'INT', 'FK'), ('qty', 'NUM', '')
    ]),
    'doc_manufacture_operation': dict(title='doc_manufacture_operation — техоперации', x=1040, y=380, w=420, tone='teal', fields=[
        ('id_doc_manufacture_operation', 'INT', 'PK'), ('production_order_id', 'INT', 'FK'), ('operation_id', 'INT', 'FK'),
        ('unit_id', 'INT', 'FK'), ('qty', 'NUM', '')
    ]),
    'doc_customer_order_line': dict(title='doc_customer_order_line — строки заказа', x=1040, y=620, w=420, tone='teal', fields=[
        ('id_doc_customer_order_line', 'INT', 'PK'), ('order_id', 'INT', 'FK'), ('item_id', 'INT', 'FK'),
        ('discount_sum', 'NUM', ''), ('unit_price', 'NUM', ''), ('line_sum', 'NUM', ''),
        ('qty', 'NUM', '')
    ]),
}

HEADER_H = 42
ROW_H = 26
PAD = 8

def box_h(e):
    return HEADER_H + len(e['fields']) * ROW_H + PAD


# (a, b, подпись, пунктир, точки маршрута, точка подписи)
rels = [
    ('dict_measure', 'dict_nomenclature', '1:N', False,
     [(235, 244), (235, 290)], (235, 267)),
    ('dict_measure', 'spec_product', '1:N', False,
     [(430, 190), (475, 190), (475, 165), (540, 165)], (452, 190)),
    ('dict_nomenclature', 'reg_price', '1:N', False,
     [(235, 498), (235, 550)], (235, 524)),
    ('dict_nomenclature', 'spec_product', '1:N (product_id)', False,
     [(430, 340), (490, 340), (490, 200), (540, 200)], (485, 340)),
    ('dict_nomenclature', 'spec_product', '1:N (component_id)', False,
     [(430, 372), (505, 372), (505, 232), (540, 232)], (485, 372)),
    ('dict_partner', 'doc_customer_order', '1:N', False,
     [(430, 900), (475, 900), (475, 520), (540, 520)], (452, 900)),
    ('doc_customer_order', 'doc_customer_order_line', '1:N', False,
     [(950, 545), (995, 545), (995, 790), (1040, 790)], (972, 545)),
    ('dict_nomenclature', 'doc_customer_order_line', '1:N', False,
     [(430, 470), (480, 470), (480, 1080), (1510, 1080), (1510, 790), (1460, 790)], (455, 470)),
    ('dict_nomenclature', 'doc_manufacture_order', '1:N', False,
     [(430, 410), (495, 410), (495, 995), (720, 995), (720, 944)], (462, 410)),
    ('dict_nomenclature', 'doc_manufacture_material', '1:N', False,
     [(430, 305), (475, 305), (475, 405), (985, 405), (985, 190), (1040, 190)], (452, 305)),
    ('dict_nomenclature', 'doc_manufacture_operation', '1:N', False,
     [(430, 480), (505, 480), (505, 680), (1005, 680), (1005, 470), (1040, 470)], (467, 480)),
    ('doc_manufacture_order', 'doc_manufacture_material', '1:N', False,
     [(950, 760), (1010, 760), (1010, 240), (1040, 240)], (980, 760)),
    ('doc_manufacture_order', 'doc_manufacture_operation', '1:N', False,
     [(950, 880), (1020, 880), (1020, 500), (1040, 500)], (985, 880)),
    # Связи со справочником мер (пунктир, янтарный)
    ('dict_measure', 'doc_manufacture_order', '1:N', True,
     [(40, 165), (14, 165), (14, 1060), (670, 1060), (670, 944)], (330, 1060)),
    ('dict_measure', 'doc_manufacture_material', '1:N', True,
     [(90, 140), (90, 128), (1120, 128), (1120, 140)], (620, 128)),
    ('dict_measure', 'doc_manufacture_operation', '1:N', True,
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
    svg.append('<text x="58" y="58" font-family="DejaVu Serif, Georgia, serif" font-size="24" font-weight="700" fill="#ffffff">Схема данных ИС заказов и производства (3НФ)</text>')
    svg.append('<text x="58" y="82" font-family="DejaVu Sans, Arial" font-size="12" fill="#d1fae5">КИМ 09.02.07-5-2027 · вариант БУ · задание 1 · PK — первичный ключ, FK — внешний ключ, 1:N — связь «один ко многим»</text>')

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
        x, y, w, tone = e['x'], e['y'], e['w'], e['tone']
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
    svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="12" font-weight="700" fill="#134e4a">Условные обозначения</text>' % (lx + 18, ly + 26))
    svg.append('<rect x="%d" y="%d" width="32" height="16" rx="8" fill="#fee2e2"/>' % (lx + 18, ly + 38))
    svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="10.5" fill="#991b1b">PK — первичный ключ</text>' % (lx + 58, ly + 50))
    svg.append('<rect x="%d" y="%d" width="32" height="16" rx="8" fill="#dcfce7"/>' % (lx + 226, ly + 38))
    svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="10.5" fill="#166534">FK — внешний ключ</text>' % (lx + 266, ly + 50))
    svg.append('<text x="%d" y="%d" font-family="DejaVu Sans, Arial" font-size="10" fill="#64748b">Пунктирные линии — ссылки на справочник мер.</text>' % (lx + 18, ly + 80))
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
