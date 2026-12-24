
Задание 2. Разработка базы данных на основании ER-диаграммы
===========================================================

__СУБД:__ SQLite 3. __Файл БД:__ `kim_09_02_07.db`.

---

Состав
------

- `create_db.sql` — создание таблиц, ограничений и заполнение справочников
  по документам заказчика.
- `import_json.py` — импорт контрагентов из `Заказчики.json`.
- `build_db.py` — сборка БД: схема + импорт JSON.
- `kim_09_02_07.db` — готовая база.
- `check.sql` — контрольные запросы.

---

Сборка
------

~~~bash
python build_db.py
~~~

Скрипт создаёт БД заново, выполняет `create_db.sql` и импортирует 6 записей
из `Заказчики.json`.

---

Наполнение
----------

| Таблица | Записей |
| :--- | ---: |
| `dict_measure` | 3 |
| `dict_nomenclature` | 9 |
| `dict_partner` | 8 (6 из JSON + исполнитель и заказчик из заказа покупателя) |
| `reg_price` | 8 |
| `spec_product` | 8 |
| `doc_customer_order` | 1 |
| `doc_customer_order_line` | 1 |
| `doc_manufacture_order` | 1 |
| `doc_manufacture_material` | 5 |
| `doc_manufacture_operation` | 3 |

---

Импорт JSON
-----------

`Заказчики.json` содержит 6 записей с полями `id`, `name`, `inn`, `addres`,
`phone`, `type`. Скрипт `import_json.py` переносит их в таблицу
`dict_partner`:

- `id` → `source_key`;
- `name` → `title`;
- `inn` → `tax_number`;
- `addres` → `addr`;
- `phone` → `tel`;
- `type` → `partner_kind`.

Повторный запуск не создаёт дублей: используется `ON CONFLICT(source_key)`.

---

Ограничения целостности
-----------------------

- Первичные ключи `row_id` во всех таблицах.
- Внешние ключи с `REFERENCES` (включая каскадное удаление позиций заказа).
- `NOT NULL`, `UNIQUE`, `CHECK` для типов, ролей, количеств, цен и статусов.
- `PRAGMA foreign_keys = ON` включается при сборке.
