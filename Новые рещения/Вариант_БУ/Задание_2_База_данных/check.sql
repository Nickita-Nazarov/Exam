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

-- Контрагенты, загруженные из Заказчики.json
select source_key, title, tax_number, addr, tel, partner_kind
from dict_partner
where source_key like '000%'
order by source_key;

-- Состав изделия
select sp.spec_kind, nom.title as component, sp.qty, u.title as unit, sp.time_norm, pr.unit_price
from spec_product sp
join dict_nomenclature nom on nom.id_dict_nomenclature = sp.component_id
join dict_measure u on u.id_dict_measure = sp.unit_id
join reg_price pr on pr.item_id = sp.component_id
order by sp.spec_kind, sp.id_spec_product;
