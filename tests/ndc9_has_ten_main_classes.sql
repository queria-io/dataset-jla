select count(*) as main_classes
from {{ ref('ndc9_classes') }}
where level = '類目'
having count(*) <> 10
