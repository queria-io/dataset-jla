{# 分類項目と国立国会図書館件名標目の対応 #}

with matches as (
    select ndc9_code, unnest(headings) as uri
    from {{ ref('stg_ndc9_classes') }}
)

select
    ndc9_code,
    split_part(uri, '/', -1) as heading_id,
    replace(uri, 'http://', 'https://') as heading_url
from matches
order by ndc9_code, heading_id
