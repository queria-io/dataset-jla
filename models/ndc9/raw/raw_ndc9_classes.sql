{# 分類項目（pipelines/ndc.py が書いた NDJSON）。取得したままの形 #}

select *
from read_json('data/ndc9/classes.ndjson', format = 'newline_delimited', columns = {
    code: 'VARCHAR',
    types: 'VARCHAR[]',
    name: 'VARCHAR',
    name_en: 'VARCHAR',
    full_name: 'VARCHAR',
    broader: 'VARCHAR[]',
    part_of: 'VARCHAR[]',
    related: 'VARCHAR[]',
    see_also: 'VARCHAR[]',
    variant_of: 'VARCHAR[]',
    sources: 'VARCHAR[]',
    notes: 'VARCHAR[]',
    index_terms: 'STRUCT(term VARCHAR, readings VARCHAR[])[]',
    headings: 'VARCHAR[]'
})
