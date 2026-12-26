"""日本十進分類法（NDC）新訂9版を取り出す。

日本図書館協会が配布する Turtle（RDF）を読み、分類項目ごとに 1 行の NDJSON にする。

出力: data/ndc9/classes.ndjson

取得元: https://www.jla.or.jp/committees/bunrui/ndc-data/
"""

import json
import zipfile
from collections.abc import Iterator
from pathlib import Path

from rdflib import RDF, RDFS, Graph, Namespace, URIRef
from rdflib.term import Node

from shared.fetch import download, replacing

URL = "https://www.jla.or.jp/wp/wp-content/uploads/2025/06/ndc9.zip"
USER_AGENT = "queria-build"
OUTPUT_DIR = Path("data/ndc9")

BASE = "http://jla.or.jp/data/ndc9#"
NDCV = Namespace("http://jla.or.jp/vocab/ndcvocab#")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")
XL = Namespace("http://www.w3.org/2008/05/skos-xl#")
NDL = Namespace("http://ndl.go.jp/dcndl/terms/")
DCT = Namespace("http://purl.org/dc/terms/")


def code(uri: Node) -> str:
    """分類記号。URI では範囲の「/」が「_」になっている。"""
    return str(uri).removeprefix(BASE).replace("_", "/")


def codes(graph: Graph, subject: Node, predicate: URIRef) -> list[str]:
    # 注参照には行き先の書かれていない空のノードがあり、中間見出しには分類表そのものに属するものがある
    return sorted(code(o) for o in graph.objects(subject, predicate) if isinstance(o, URIRef) and code(o))


def fragments(graph: Graph, subject: Node, predicate: URIRef) -> list[str]:
    return sorted(str(o).split("#")[-1] for o in graph.objects(subject, predicate))


def label(graph: Graph, subject: Node, language: str) -> str | None:
    return next((str(o) for o in graph.objects(subject, SKOS.prefLabel) if o.language == language), None)


def index_term(graph: Graph, node: Node) -> dict:
    return {
        "term": str(graph.value(node, XL.literalForm)),
        "readings": sorted(str(o) for o in graph.objects(node, NDL.transcription)),
    }


def ndc_class(graph: Graph, subject: Node) -> dict:
    return {
        "code": str(graph.value(subject, SKOS.notation)),
        "types": fragments(graph, subject, RDF.type),
        "name": label(graph, subject, "ja"),
        "name_en": label(graph, subject, "en"),
        "full_name": str(graph.value(subject, RDFS.label)),
        "broader": codes(graph, subject, SKOS.broader),
        "part_of": codes(graph, subject, DCT.isPartOf),
        "related": codes(graph, subject, SKOS.related),
        "see_also": codes(graph, subject, RDFS.seeAlso),
        "variant_of": codes(graph, subject, NDCV.variantOf),
        "sources": fragments(graph, subject, NDCV.source),
        "notes": sorted(str(o) for o in graph.objects(subject, SKOS.note)),
        "index_terms": sorted(
            (index_term(graph, o) for o in graph.objects(subject, NDCV.indexedTerm)), key=lambda t: t["term"]
        ),
        "headings": sorted(str(o) for o in graph.objects(subject, SKOS.relatedMatch)),
    }


def classes(graph: Graph) -> Iterator[dict]:
    """分類記号を持つ項目。分類表そのものを表す行には記号が無い。"""
    return (ndc_class(graph, subject) for subject in sorted(graph.subjects(SKOS.notation)))


def download_ndc() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    archive = OUTPUT_DIR / "ndc9.zip"
    download(URL, archive, user_agent=USER_AGENT)
    with zipfile.ZipFile(archive) as z:
        (member,) = [name for name in z.namelist() if name.endswith("ndc9.ttl") and "__MACOSX" not in name]
        graph = Graph().parse(data=z.read(member), format="turtle")
    rows = list(classes(graph))
    if not rows:
        raise RuntimeError(f"no classes in {URL}")
    with replacing(OUTPUT_DIR / "classes.ndjson") as partial:
        partial.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    return len(rows)
