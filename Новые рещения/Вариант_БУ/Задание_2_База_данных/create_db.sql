--──────────────────────────────────────────────────────────────────────
-- КИМ 09.02.07-5-2027, вариант БУ, задание 2
-- Создание базы данных на основании ER-диаграммы (SQLite 3)
--──────────────────────────────────────────────────────────────────────
pragma foreign_keys = on;

drop table if exists doc_manufacture_operation;
drop table if exists doc_manufacture_material;
drop table if exists doc_manufacture_order;
drop table if exists doc_customer_order_line;
drop table if exists doc_customer_order;
drop table if exists reg_price;
drop table if exists spec_product;
drop table if exists dict_partner;
drop table if exists dict_nomenclature;
drop table if exists dict_measure;

-- Справочник единиц измерения
create table dict_measure (
    row_id          INTEGER primary key autoincrement,
    title        TEXT not null unique
);

-- Номенклатура: продукция, материалы, технологические операции
create table dict_nomenclature (
    row_id              INTEGER primary key autoincrement,
    sku            TEXT not null unique,
    title            TEXT not null,
    kind       TEXT not null check (kind in ('product', 'material', 'operation', 'service')),
    measure_ref         INTEGER not null references dict_measure(row_id),
    mfg_code TEXT unique
);

-- Контрагенты (поставщики, покупатели, исполнители)
create table dict_partner (
    row_id          INTEGER primary key autoincrement,
    source_key TEXT unique,
    title        TEXT not null,
    tax_number         TEXT,
    addr     TEXT,
    tel       TEXT,
    partner_kind        TEXT not null check (partner_kind in ('Поставщик', 'Покупатель', 'Исполнитель'))
);

-- Спецификация продукции: нормы расхода материалов и нормы времени операций
create table spec_product (
    row_id           INTEGER primary key autoincrement,
    product_ref   INTEGER not null references dict_nomenclature(row_id),
    spec_kind    TEXT not null check (spec_kind in ('material', 'operation')),
    component_ref INTEGER not null references dict_nomenclature(row_id),
    qty     REAL not null check (qty > 0),
    measure_ref      INTEGER not null references dict_measure(row_id),
    time_norm    REAL,
    unique (product_ref, spec_kind, component_ref)
);

-- Цены номенклатуры
create table reg_price (
    row_id         INTEGER primary key autoincrement,
    nomenclature_ref    INTEGER not null references dict_nomenclature(row_id),
    unit_price      REAL not null check (unit_price >= 0),
    curr_code   TEXT not null default 'RUB',
    effective_date TEXT not null default '2026-01-01',
    unique (nomenclature_ref, effective_date)
);

-- Заказ покупателя
create table doc_customer_order (
    row_id           INTEGER primary key autoincrement,
    doc_no       TEXT not null,
    doc_date   TEXT not null,
    executor_ref  INTEGER references dict_partner(row_id),
    customer_ref  INTEGER not null references dict_partner(row_id),
    doc_sum REAL not null default 0 check (doc_sum >= 0)
);

-- Позиции заказа покупателя
create table doc_customer_order_line (
    row_id       INTEGER primary key autoincrement,
    order_ref INTEGER not null references doc_customer_order(row_id) on delete cascade,
    nomenclature_ref  INTEGER not null references dict_nomenclature(row_id),
    qty REAL not null check (qty > 0),
    unit_price    REAL not null check (unit_price >= 0),
    discount_sum REAL not null default 0 check (discount_sum >= 0),
    line_sum   REAL not null check (line_sum >= 0)
);

-- Заказ на производство
create table doc_manufacture_order (
    row_id          INTEGER primary key autoincrement,
    doc_no      TEXT not null,
    start_date TEXT not null,
    department    TEXT,
    product_ref  INTEGER not null references dict_nomenclature(row_id),
    qty    REAL not null check (qty > 0),
    measure_ref     INTEGER not null references dict_measure(row_id)
);

-- Потребность заказа на производство в материалах
create table doc_manufacture_material (
    row_id                  INTEGER primary key autoincrement,
    manufacture_order_ref INTEGER not null references doc_manufacture_order(row_id) on delete cascade,
    nomenclature_ref             INTEGER not null references dict_nomenclature(row_id),
    qty            REAL not null check (qty > 0),
    measure_ref             INTEGER not null references dict_measure(row_id)
);

-- Технологические операции заказа на производство
create table doc_manufacture_operation (
    row_id                  INTEGER primary key autoincrement,
    manufacture_order_ref INTEGER not null references doc_manufacture_order(row_id) on delete cascade,
    operation_ref        INTEGER not null references dict_nomenclature(row_id),
    qty            REAL not null check (qty > 0),
    measure_ref             INTEGER not null references dict_measure(row_id)
);

--──────────────────────────────────────────────────────────────────────
-- Начальное заполнение справочников (по документам заказчика)
--──────────────────────────────────────────────────────────────────────
insert into dict_measure (row_id, title) values
    (1, 'шт'),
    (2, 'тыс. шт'),
    (3, 'ч');

insert into dict_nomenclature (row_id, sku, title, kind, measure_ref, mfg_code) values
    (1, 'ФР-00000034', 'Стол кухонный "Самобранка"', 'product', 1, 'НФ-00000006'),
    (2, 'ФР-00000009', 'Столешница круглая', 'material', 1, null),
    (3, 'ФР-00000013', 'Мебельная деталь 500х800', 'material', 1, null),
    (4, 'ФР-00000016', 'Мебельная деталь 600х800', 'material', 1, null),
    (5, 'ФР-00000027', 'Евровинт 6,5х5', 'material', 2, null),
    (6, 'ФР-00000026', 'Опора', 'material', 1, null),
    (7, 'ФР-00000053', 'Сборка модулей', 'operation', 3, null),
    (8, 'ФР-00000052', 'Распил ДСП, МДФ и листового материала', 'operation', 3, null),
    (9, 'ФР-00000494', 'Упаковка', 'operation', 1, null);

insert into reg_price (nomenclature_ref, unit_price, curr_code, effective_date) values
    (2, 3250.00, 'RUB', '2026-01-01'),
    (3, 95.00,   'RUB', '2026-01-01'),
    (4, 140.00,  'RUB', '2026-01-01'),
    (5, 595.00,  'RUB', '2026-01-01'),
    (6, 245.00,  'RUB', '2026-01-01'),
    (7, 1400.00, 'RUB', '2026-01-01'),
    (8, 450.00,  'RUB', '2026-01-01'),
    (9, 950.00,  'RUB', '2026-01-01');

-- Спецификация изделия «Стол кухонный "Самобранка"» (на 1 изделие)
insert into spec_product (product_ref, spec_kind, component_ref, qty, measure_ref, time_norm) values
    (1, 'material',  2, 1.000, 1, null),
    (1, 'material',  3, 2.000, 1, null),
    (1, 'material',  4, 4.000, 1, null),
    (1, 'material',  5, 0.012, 2, null),
    (1, 'material',  6, 4.000, 1, null),
    (1, 'operation', 7, 1.000, 3, 0.75),
    (1, 'operation', 8, 1.000, 3, 1.50),
    (1, 'operation', 9, 1.000, 1, 0.50);

--──────────────────────────────────────────────────────────────────────
-- Контрагенты из файла Заказчики.json (импорт выполняется import_json.py)
-- Ниже — исполнитель и заказчик из документов «Заказ покупателя.xlsx»
--──────────────────────────────────────────────────────────────────────
insert into dict_partner (source_key, title, tax_number, addr, tel, partner_kind) values
    ('EXEC-1', 'ООО ТД "Вершина"', null, null, null, 'Исполнитель'),
    ('CUST-1', 'ИП Томилин Александр Сергеевич', null, null, null, 'Покупатель');

--──────────────────────────────────────────────────────────────────────
-- Заказ покупателя № 1 от 22.04.2026
--──────────────────────────────────────────────────────────────────────
insert into doc_customer_order (row_id, doc_no, doc_date, executor_ref, customer_ref, doc_sum)
select 1, '1', '2026-04-22',
       (select row_id from dict_partner where source_key = 'EXEC-1'),
       (select row_id from dict_partner where source_key = 'CUST-1'),
       26828.00;

insert into doc_customer_order_line (order_ref, nomenclature_ref, qty, unit_price, discount_sum, line_sum) values
    (1, 1, 2.0, 14120.00, 1412.00, 26828.00);

--──────────────────────────────────────────────────────────────────────
-- Заказ на производство № 1 от 23.04.2026
--──────────────────────────────────────────────────────────────────────
insert into doc_manufacture_order (row_id, doc_no, start_date, department, product_ref, qty, measure_ref) values
    (1, '1', '2026-04-23', 'Основное подразделение', 1, 2.0, 1);

insert into doc_manufacture_material (manufacture_order_ref, nomenclature_ref, qty, measure_ref) values
    (1, 2, 2.000, 1),
    (1, 3, 4.000, 1),
    (1, 4, 8.000, 1),
    (1, 5, 0.024, 2),
    (1, 6, 8.000, 1);

insert into doc_manufacture_operation (manufacture_order_ref, operation_ref, qty, measure_ref) values
    (1, 7, 2.0, 3),
    (1, 8, 2.0, 3),
    (1, 9, 2.0, 1);
