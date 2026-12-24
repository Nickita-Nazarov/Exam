# coding: utf-8
"""Импорт справочника заказчиков из Заказчики.json в таблицу dict_partner."""
import json
import os
import sqlite3
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "kim_09_02_07.db")
JSON_PATH = os.path.join(BASE, "..", "Исходные_данные", "Заказчики.json")


def import_customers(db_path=DB, json_path=JSON_PATH):
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)

    con = sqlite3.connect(db_path)
    con.execute("PRAGMA foreign_keys = ON")
    sql = '''
        INSERT INTO dict_partner (source_key, title, tax_number, addr, tel, partner_kind)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(source_key) DO UPDATE SET
            title = excluded.title,
            tax_number = excluded.tax_number,
            addr = excluded.addr,
            tel = excluded.tel,
            partner_kind = excluded.partner_kind
    '''
    for row in data:
        con.execute(sql, (
            row.get("id"),
            row.get("name", "").strip(),
            row.get("inn") or None,
            row.get("addres") or None,
            row.get("phone") or None,
            row.get("type", "Покупатель"),
        ))
    con.commit()
    count = con.execute('SELECT COUNT(*) FROM dict_partner WHERE source_key LIKE "000%"').fetchone()[0]
    con.close()
    print("Импортировано записей из JSON:", count)
    return count


if __name__ == "__main__":
    import_customers()
