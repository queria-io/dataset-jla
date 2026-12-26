{# 分類項目どうしの参照。配布元の記載のまま 1 行ずつにする #}

with relations as (
    select ndc9_code, 'をも見よ' as relation, unnest(related) as related_code
    from {{ ref('stg_ndc9_classes') }}
    union all
    select ndc9_code, '注参照', unnest(see_also)
    from {{ ref('stg_ndc9_classes') }}
    union all
    select ndc9_code, '二者択一', unnest(variant_of)
    from {{ ref('stg_ndc9_classes') }}
)

select
    relations.ndc9_code,
    classes.name,
    relations.relation,
    relations.related_code,
    related.name as related_name
from relations
join {{ ref('stg_ndc9_classes') }} as classes on classes.ndc9_code = relations.ndc9_code
left join {{ ref('stg_ndc9_classes') }} as related on related.ndc9_code = relations.related_code
order by relations.ndc9_code, relations.relation, relations.related_code
