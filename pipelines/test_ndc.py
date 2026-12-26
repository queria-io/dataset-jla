from rdflib import Graph

from pipelines.ndc import classes

TTL = """
@prefix ndc9: <http://jla.or.jp/data/ndc9#> .
@prefix ndcv: <http://jla.or.jp/vocab/ndcvocab#> .
@prefix ndlsh: <http://id.ndl.go.jp/auth/ndlsh/> .
@prefix ndl: <http://ndl.go.jp/dcndl/terms/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xl: <http://www.w3.org/2008/05/skos-xl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix dct: <http://purl.org/dc/terms/> .

ndc9: a skos:ConceptScheme .

ndc9:543.6 a skos:Concept ;
  rdfs:label "発電--風力発電" ;
  skos:prefLabel "風力発電"@ja, "Wind power"@en ;
  skos:notation "543.6" ;
  ndcv:indexedTerm [ xl:literalForm "干支" ; ndl:transcription "カンシ", "エト" ] ;
  skos:broader ndc9:543 ;
  skos:related ndc9:491.376_.377 ;
  rdfs:seeAlso [] ;
  skos:relatedMatch ndlsh:00573001 .

<http://jla.or.jp/data/ndc9#016_018> a skos:Collection ;
  rdfs:label "図書館--各種の図書館" ;
  skos:prefLabel "各種の図書館"@ja ;
  skos:notation "016/018" ;
  dct:isPartOf ndc9:01 .
"""


def rows():
    return {row["code"]: row for row in classes(Graph().parse(data=TTL, format="turtle"))}


def test_scheme_is_not_a_class():
    assert set(rows()) == {"016/018", "543.6"}


def test_class():
    row = rows()["543.6"]
    assert (row["name"], row["name_en"]) == ("風力発電", "Wind power")
    assert row["broader"] == ["543"]
    # URI の「_」は「/」に戻す
    assert row["related"] == ["491.376/.377"]
    # 行き先の無い注参照は入れない
    assert row["see_also"] == []
    assert row["index_terms"] == [{"term": "干支", "readings": ["エト", "カンシ"]}]
    assert row["headings"] == ["http://id.ndl.go.jp/auth/ndlsh/00573001"]


def test_range():
    row = rows()["016/018"]
    assert row["types"] == ["Collection"]
    assert row["part_of"] == ["01"]
