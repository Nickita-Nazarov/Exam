-- Контрольные запросы к БД задания 2
select 'dict_measure' as table_name, count(*) as rows_count from dict_measure
union all select 'dict_nomenclature', count(*) from dict_nomenclature
union all select 'dict_partner', count(*) from dict_partner
union all select 'reg_price', count(*) from reg_price
union all select 'spec_product', count(*) from spec_product
union all select 'doc_customer_order', count(*) from doc_customer_order
union all select 'doc_customer_order_line', count(*) from doc_customer_order_line
union all select 'doc_manufacture_order', count(*) from doc_manufacture_order
union all select 'doc_manufacture_material', count(*) from doc_manufacture_material
union all select 'doc_manufacture_operation', count(*) from doc_manufacture_operation;

-- Контрагенты, импортированные из JSON
select source_key, title, tax_number, addr, tel, partner_kind
from dict_partner
where source_key like '000%'
order by source_key;

-- Спецификация изделия
select ps.spec_kind, i.title as component, ps.qty, u.title as unit, ps.time_norm, p.unit_price
from spec_product ps
join dict_nomenclature i on i.row_id = ps.component_ref
join dict_measure u on u.row_id = ps.measure_ref
join reg_price p on p.nomenclature_ref = ps.component_ref
order by ps.spec_kind, ps.row_id;
