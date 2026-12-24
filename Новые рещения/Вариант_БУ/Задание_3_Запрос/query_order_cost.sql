--──────────────────────────────────────────────────────────────────────
-- КИМ 09.02.07-5-2027, вариант БУ, задание 3
-- Итоговая калькуляция заказа покупателя:
--   * MATERIALS: qty из spec_product * unit_price из reg_price;
--   * OPERATIONS: time_norm из spec_product * unit_price из reg_price;
--   * сумма по одному изделию умножается на количество позиции заказа.
--──────────────────────────────────────────────────────────────────────
with cte_materials as (
    select sp.product_id,
           sum(sp.qty * pr.unit_price) as cost_one
    from spec_product sp
    join reg_price pr on pr.item_id = sp.component_id
    where sp.spec_kind = 'material'
    group by sp.product_id
),
cte_operations as (
    select sp.product_id,
           sum(sp.time_norm * pr.unit_price) as cost_one
    from spec_product sp
    join reg_price pr on pr.item_id = sp.component_id
    where sp.spec_kind = 'operation'
    group by sp.product_id
)
select
    ord.doc_no                                                        as doc_no,
    ord.doc_date                                                      as doc_date,
    ptn.title                                                         as customer_title,
    nom.title                                                         as product_title,
    lin.qty                                                           as order_qty,
    round(coalesce(mt.cost_one, 0), 2)                                as mat_cost_unit,
    round(coalesce(op.cost_one, 0), 2)                                as op_cost_unit,
    round(lin.qty * coalesce(mt.cost_one, 0), 2)                      as mat_cost_total,
    round(lin.qty * coalesce(op.cost_one, 0), 2)                      as op_cost_total,
    round(lin.qty * (coalesce(mt.cost_one, 0) + coalesce(op.cost_one, 0)), 2) as mfg_cost,
    round(lin.line_sum, 2)                                            as order_sum,
    round(lin.line_sum - lin.qty * (coalesce(mt.cost_one, 0) + coalesce(op.cost_one, 0)), 2) as gross_margin
from doc_customer_order ord
join doc_customer_order_line lin on lin.order_id = ord.id_doc_customer_order
join dict_nomenclature nom on nom.id_dict_nomenclature = lin.item_id
join dict_partner ptn on ptn.id_dict_partner = ord.customer_id
left join cte_materials mt on mt.product_id = nom.id_dict_nomenclature
left join cte_operations op on op.product_id = nom.id_dict_nomenclature
order by ord.doc_date, ord.doc_no;
