{# 分類項目。1 行が 1 つの分類記号 #}

select
    ndc9_code,
    name,
    name_en,
    full_name,
    level,
    is_alternative,
    parent_code,
    origin,
    notes,
    'https://www.jla.or.jp/committees/bunrui/ndc-data/' as source_url
from {{ ref('stg_ndc9_classes') }}
order by ndc9_code
