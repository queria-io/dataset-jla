{# 上位の分類項目が必ずあり、上位が無いのは配布元が最上位とした項目だけ #}
select c.ndc9_code
from {{ ref('ndc9_classes') }} as c
left join {{ ref('ndc9_classes') }} as p on p.ndc9_code = c.parent_code
where (c.parent_code is null and c.level not in ('類目', '綱目', '中間見出し')) or (c.parent_code is not null and p.ndc9_code is null)
