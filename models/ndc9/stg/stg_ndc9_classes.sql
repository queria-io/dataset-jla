{# 分類項目。段階・二者択一・追加元を読める値にする #}

select
    code as ndc9_code,
    name,
    name_en,
    nullif(full_name, '〔〕') as full_name,
    case
        when list_contains(types, 'Collection') then '中間見出し'
        when length(code) = 1 then '類目'
        when length(code) = 2 then '綱目'
        when length(code) = 3 then '要目'
        else '細目'
    end as level,
    list_contains(types, 'Variant') as is_alternative,
    -- 中間見出しは、属する分類項目を上位とする
    coalesce(broader[1], part_of[1]) as parent_code,
    case sources[1]
        when 'relindex' then '相関索引'
        when 'ndlsh' then '件名標目表'
        when 'aux_c2' then '地理区分'
        when 'aux_c4' then '言語区分'
        when 'aux_c5' then '言語共通区分'
        when 'aux_c6' then '文学共通区分'
        else case when len(sources) = 0 then '本表' else error('unknown source: ' || sources[1]) end
    end as origin,
    notes,
    related,
    see_also,
    variant_of,
    index_terms,
    headings
from {{ ref('raw_ndc9_classes') }}
