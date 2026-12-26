{# 分類項目に付いた索引語。1 行が 1 つの分類記号の 1 つの言葉 #}

with terms as (
    select ndc9_code, unnest(index_terms, recursive := true)
    from {{ ref('stg_ndc9_classes') }}
)

select ndc9_code, term, readings
from terms
order by ndc9_code, term
