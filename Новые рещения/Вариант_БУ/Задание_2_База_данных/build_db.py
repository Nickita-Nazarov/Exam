# coding: utf-8
"""Сборка учебной БД: схема + справочники + импорт JSON."""
import os
import sqlite3
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "kim_09_02_07.db")
SQL = os.path.join(BASE, "create_db.sql")

sys.path.insert(0, BASE)
from import_json import import_customers  # noqa: E402

if os.path.exists(DB):
    os.remove(DB)

con = sqlite3.connect(DB)
con.executescript(open(SQL, encoding="utf-8").read())
con.commit()
con.close()

import_customers()

con = sqlite3.connect(DB)
print('\nПроверка наполнения:')
for t in ["dict_measure", "dict_nomenclature", "dict_partner", "reg_price", "spec_product",
          "doc_customer_order", "doc_customer_order_line", "doc_manufacture_order",
          "doc_manufacture_material", "doc_manufacture_operation"]:
    n = con.execute("SELECT COUNT(*) FROM %s" % t).fetchone()[0]
    print("  %-28s %d" % (t, n))
print('\nЗаказчики:')
for row in con.execute("SELECT source_key, title, partner_kind FROM dict_partner ORDER BY id_dict_partner"):
    print("  ", row)
con.close()
print('\nБД создана:', DB)
