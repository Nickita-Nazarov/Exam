
Задание 2. Развёртывание базы данных
====================================

__СУБД:__ SQLite 3. __Файл:__ `kim_09_02_07.db`.

---

Набор файлов
------------

- `create_db.sql` — определения 10 таблиц, связей, ограничений и стартовых справочников;
- `import_json.py` — перенос контрагентов из `Заказчики.json`;
- `build_db.py` — полная пересборка базы: схема + импорт + отчёт;
- `check.sql` — контрольные SELECT-запросы;
- `kim_09_02_07.db` — готовая база для проверки.

---

Сборка
------

~~~bash
python build_db.py
~~~

Перед созданием таблиц существующий файл БД удаляется. После выполнения
`create_db.sql` загружаются 6 записей из `Заказчики.json`; повторный импорт
не дублирует строки благодаря `ON CONFLICT(source_key)`.

---

Наполнение таблиц
-----------------

| Таблица | Строк |
| :--- | ---: |
| `dict_measure` | 3 |
| `dict_nomenclature` | 9 |
| `dict_partner` | 8 (6 из JSON + исполнитель и заказчик) |
| `reg_price` | 8 |
| `spec_product` | 8 |
| `doc_customer_order` | 1 |
| `doc_customer_order_line` | 1 |
| `doc_manufacture_order` | 1 |
| `doc_manufacture_material` | 5 |
| `doc_manufacture_operation` | 3 |

---

Соответствие полей JSON
-----------------------

Исходные ключи `id`, `name`, `inn`, `addres`, `phone`, `type` отображаются
в колонки `source_key`, `title`, `tax_number`, `addr`, `tel`, `partner_kind`
таблицы `dict_partner`.

---

Целостность
-----------

Первичные ключи именуются `id_<название таблицы>` и объявлены во всех таблицах.
Внешние ключи (`unit_id`, `item_id`, `product_id`, `component_id`, `order_id`,
`customer_id`, `executor_id`, `operation_id`, `production_order_id`) ссылаются
на соответствующие справочники; для дочерних таблиц включено каскадное удаление.
Дополнительно заданы `NOT NULL`, `UNIQUE` и `CHECK`, а при подключении
выполняется `PRAGMA foreign_keys = ON`.
