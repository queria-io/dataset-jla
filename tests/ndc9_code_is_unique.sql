{# 分類記号は 1 行に 1 つ。名前が無いのは、分類表が使わないとした記号だけ #}
select ndc9_code
from {{ ref('ndc9_classes') }}
group by ndc9_code
having count(*) > 1 or count(name) + count(*) filter (list_contains(notes, '不使用分類')) = 0
