-- =====================================================================
-- КИМ 09.02.07-5-2027, вариант БУ, задание 2
-- Создание базы данных на основании ER-диаграммы (SQLite 3)
-- =====================================================================
PRAGMA foreign_keys = ON;
DROP TABLE IF EXISTS doc_manufacture_operation;
DROP TABLE IF EXISTS doc_manufacture_material;
DROP TABLE IF EXISTS doc_manufacture_order;
DROP TABLE IF EXISTS doc_customer_order_line;
DROP TABLE IF EXISTS doc_customer_order;
DROP TABLE IF EXISTS reg_price;
DROP TABLE IF EXISTS spec_product;
DROP TABLE IF EXISTS dict_partner;
DROP TABLE IF EXISTS dict_nomenclature;
DROP TABLE IF EXISTS dict_measure;
-- Справочник единиц измерения
CREATE TABLE dict_measure (
    id_dict_measure INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL UNIQUE
);
-- Номенклатура: продукция, материалы, технологические операции
CREATE TABLE dict_nomenclature (
    id_dict_nomenclature INTEGER PRIMARY KEY AUTOINCREMENT,
    unit_id INTEGER NOT NULL references dict_measure(id_dict_measure),
    sku TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    mfg_code TEXT UNIQUE,
    kind TEXT NOT NULL CHECK (kind IN ('product', 'material', 'operation', 'service'))
);
-- Контрагенты (поставщики, покупатели, исполнители)
CREATE TABLE dict_partner (
    id_dict_partner INTEGER PRIMARY KEY AUTOINCREMENT,
    tax_number TEXT,
    title TEXT NOT NULL,
    partner_kind TEXT NOT NULL CHECK (partner_kind IN ('Поставщик', 'Покупатель', 'Исполнитель')),
    addr TEXT,
    tel TEXT,
    source_key TEXT UNIQUE
);
-- Спецификация продукции: нормы расхода материалов и нормы времени операций
CREATE TABLE spec_product (
    id_spec_product INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL references dict_nomenclature(id_dict_nomenclature),
    component_id INTEGER NOT NULL references dict_nomenclature(id_dict_nomenclature),
    unit_id INTEGER NOT NULL references dict_measure(id_dict_measure),
    time_norm REAL,
    qty REAL NOT NULL CHECK (qty > 0),
    spec_kind TEXT NOT NULL CHECK (spec_kind IN ('material', 'operation')),
    UNIQUE (product_id, spec_kind, component_id)
);
-- Цены номенклатуры
CREATE TABLE reg_price (
    id_reg_price INTEGER PRIMARY KEY AUTOINCREMENT,
    item_id INTEGER NOT NULL references dict_nomenclature(id_dict_nomenclature),
    effective_date TEXT NOT NULL DEFAULT '2026-01-01',
    curr_code TEXT NOT NULL DEFAULT 'RUB',
    unit_price REAL NOT NULL CHECK (unit_price >= 0),
    UNIQUE (item_id, effective_date)
);
-- Заказ покупателя
CREATE TABLE doc_customer_order (
    id_doc_customer_order INTEGER PRIMARY KEY AUTOINCREMENT,
    executor_id INTEGER references dict_partner(id_dict_partner),
    customer_id INTEGER NOT NULL references dict_partner(id_dict_partner),
    doc_no TEXT NOT NULL,
    doc_sum REAL NOT NULL DEFAULT 0 CHECK (doc_sum >= 0),
    doc_date TEXT NOT NULL
);
-- Позиции заказа покупателя
CREATE TABLE doc_customer_order_line (
    id_doc_customer_order_line INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL references doc_customer_order(id_doc_customer_order) ON DELETE CASCADE,
    item_id INTEGER NOT NULL references dict_nomenclature(id_dict_nomenclature),
    discount_sum REAL NOT NULL DEFAULT 0 CHECK (discount_sum >= 0),
    unit_price REAL NOT NULL CHECK (unit_price >= 0),
    line_sum REAL NOT NULL CHECK (line_sum >= 0),
    qty REAL NOT NULL CHECK (qty > 0)
);
-- Заказ на производство
CREATE TABLE doc_manufacture_order (
    id_doc_manufacture_order INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL references dict_nomenclature(id_dict_nomenclature),
    unit_id INTEGER NOT NULL references dict_measure(id_dict_measure),
    start_date TEXT NOT NULL,
    doc_no TEXT NOT NULL,
    qty REAL NOT NULL CHECK (qty > 0),
    department TEXT
);
-- Потребность заказа на производство в материалах
CREATE TABLE doc_manufacture_material (
    id_doc_manufacture_material INTEGER PRIMARY KEY AUTOINCREMENT,
    production_order_id INTEGER NOT NULL references doc_manufacture_order(id_doc_manufacture_order) ON DELETE CASCADE,
    item_id INTEGER NOT NULL references dict_nomenclature(id_dict_nomenclature),
    unit_id INTEGER NOT NULL references dict_measure(id_dict_measure),
    qty REAL NOT NULL CHECK (qty > 0)
);
-- Технологические операции заказа на производство
CREATE TABLE doc_manufacture_operation (
    id_doc_manufacture_operation INTEGER PRIMARY KEY AUTOINCREMENT,
    production_order_id INTEGER NOT NULL references doc_manufacture_order(id_doc_manufacture_order) ON DELETE CASCADE,
    operation_id INTEGER NOT NULL references dict_nomenclature(id_dict_nomenclature),
    unit_id INTEGER NOT NULL references dict_measure(id_dict_measure),
    qty REAL NOT NULL CHECK (qty > 0)
);
-- ---------------------------------------------------------------------
-- Начальное заполнение справочников (по документам заказчика)
-- ---------------------------------------------------------------------
INSERT INTO dict_measure (id_dict_measure, title) VALUES
    (1, 'шт'),
    (2, 'тыс. шт'),
    (3, 'ч');
INSERT INTO dict_nomenclature (id_dict_nomenclature, unit_id, sku, title, mfg_code, kind) VALUES
    (1, 1, 'ФР-00000034', 'Стол кухонный "Самобранка"', 'НФ-00000006', 'product'),
    (2, 1, 'ФР-00000009', 'Столешница круглая', NULL, 'material'),
    (3, 1, 'ФР-00000013', 'Мебельная деталь 500х800', NULL, 'material'),
    (4, 1, 'ФР-00000016', 'Мебельная деталь 600х800', NULL, 'material'),
    (5, 2, 'ФР-00000027', 'Евровинт 6,5х5', NULL, 'material'),
    (6, 1, 'ФР-00000026', 'Опора', NULL, 'material'),
    (7, 3, 'ФР-00000053', 'Сборка модулей', NULL, 'operation'),
    (8, 3, 'ФР-00000052', 'Распил ДСП, МДФ и листового материала', NULL, 'operation'),
    (9, 1, 'ФР-00000494', 'Упаковка', NULL, 'operation');
INSERT INTO reg_price (item_id, effective_date, curr_code, unit_price) VALUES
    (2, '2026-01-01', 'RUB', 3250.00),
    (3, '2026-01-01', 'RUB', 95.00),
    (4, '2026-01-01', 'RUB', 140.00),
    (5, '2026-01-01', 'RUB', 595.00),
    (6, '2026-01-01', 'RUB', 245.00),
    (7, '2026-01-01', 'RUB', 1400.00),
    (8, '2026-01-01', 'RUB', 450.00),
    (9, '2026-01-01', 'RUB', 950.00);
-- Спецификация изделия «Стол кухонный "Самобранка"» (на 1 изделие)
INSERT INTO spec_product (product_id, component_id, unit_id, time_norm, qty, spec_kind) VALUES
    (1, 2, 1, NULL, 1.000, 'material'),
    (1, 3, 1, NULL, 2.000, 'material'),
    (1, 4, 1, NULL, 4.000, 'material'),
    (1, 5, 2, NULL, 0.012, 'material'),
    (1, 6, 1, NULL, 4.000, 'material'),
    (1, 7, 3, 0.75, 1.000, 'operation'),
    (1, 8, 3, 1.50, 1.000, 'operation'),
    (1, 9, 1, 0.50, 1.000, 'operation');
-- ---------------------------------------------------------------------
-- Контрагенты из файла Заказчики.json (импорт выполняется import_json.py)
-- Ниже — исполнитель и заказчик из документов «Заказ покупателя.xlsx»
-- ---------------------------------------------------------------------
INSERT INTO dict_partner (tax_number, title, partner_kind, addr, tel, source_key) VALUES
    (NULL, 'ООО ТД "Вершина"', 'Исполнитель', NULL, NULL, 'EXEC-1'),
    (NULL, 'ИП Томилин Александр Сергеевич', 'Покупатель', NULL, NULL, 'CUST-1');
-- ---------------------------------------------------------------------
-- Заказ покупателя № 1 от 22.04.2026
-- ---------------------------------------------------------------------
INSERT INTO doc_customer_order (id_doc_customer_order, doc_no, doc_date, executor_id, customer_id, doc_sum)
SELECT 1, '1', '2026-04-22',
       (SELECT id_dict_partner FROM dict_partner WHERE source_key = 'EXEC-1'),
       (SELECT id_dict_partner FROM dict_partner WHERE source_key = 'CUST-1'),
       26828.00;
INSERT INTO doc_customer_order_line (order_id, item_id, discount_sum, unit_price, line_sum, qty) VALUES
    (1, 1, 1412.00, 14120.00, 26828.00, 2.0);
-- ---------------------------------------------------------------------
-- Заказ на производство № 1 от 23.04.2026
-- ---------------------------------------------------------------------
INSERT INTO doc_manufacture_order (id_doc_manufacture_order, product_id, unit_id, start_date, doc_no, qty, department) VALUES
    (1, 1, 1, '2026-04-23', '1', 2.0, 'Основное подразделение');
INSERT INTO doc_manufacture_material (production_order_id, item_id, unit_id, qty) VALUES
    (1, 2, 1, 2.000),
    (1, 3, 1, 4.000),
    (1, 4, 1, 8.000),
    (1, 5, 2, 0.024),
    (1, 6, 1, 8.000);
INSERT INTO doc_manufacture_operation (production_order_id, operation_id, unit_id, qty) VALUES
    (1, 7, 3, 2.0),
    (1, 8, 3, 2.0),
    (1, 9, 1, 2.0);
