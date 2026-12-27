# 日本十進分類法（日本図書館協会）

日本の図書館が本を主題で分けるときに使う、日本十進分類法（NDC）新訂9版の分類表です。日本図書館協会が公開する [NDCデータ](https://www.jla.or.jp/committees/bunrui/ndc-data/) から作ります。

## テーブル

| テーブル | 内容 |
| --- | --- |
| `ndc9.classes` | 分類記号と名前、上位の分類記号、注記 |
| `ndc9.index_terms` | 言葉から分類記号を探すための索引語とよみ |
| `ndc9.subject_headings` | 分類記号と、国立国会図書館の件名標目の対応 |
| `ndc9.relations` | 分類項目どうしの参照 |

## 使い方

言葉から分類記号を探す:

```sql
SELECT t.term, c.ndc9_code, c.full_name
FROM jla.ndc9.index_terms AS t
JOIN jla.ndc9.classes AS c USING (ndc9_code)
WHERE t.term LIKE '%風力%'
ORDER BY c.ndc9_code;
```

国立国会図書館デジタルコレクションの図書を、分類の名前ごとに数える。本の記号は分類表より細かいことがあるので、記号の先頭が一致する最も長い項目の名前を付けます:

```sql
WITH books AS (
    SELECT code, count(*) AS books
    FROM (SELECT unnest(ndc9_codes) AS code FROM ndl.digital_collections.books)
    GROUP BY code
),
named AS (
    SELECT b.code, any_value(b.books) AS books, arg_max(c.full_name, length(c.ndc9_code)) AS name
    FROM books AS b
    JOIN jla.ndc9.classes AS c ON starts_with(b.code, c.ndc9_code)
    WHERE c.level <> '中間見出し'
    GROUP BY b.code
)
SELECT name, sum(books) AS books
FROM named
GROUP BY name
ORDER BY books DESC
LIMIT 20;
```

分類記号に対応する件名を並べる:

```sql
SELECT s.ndc9_code, h.name
FROM jla.ndc9.subject_headings AS s
JOIN ndl.subject_headings.headings AS h USING (heading_id)
WHERE s.ndc9_code = '543.6';
```

## 注意

- 日本図書館協会は、もとのデータが 1995 年の冊子版で、その後の正誤が反映されていない場合があると案内しています
- 本表に無く、索引や補助表から機械で作られた分類項目も入っています。`classes` の `origin` で見分けられます

## 出典と利用条件

日本図書館協会「NDCデータ（NDC9版）」を加工しています。データは日本図書館協会分類委員会と国立国会図書館の共同研究の成果で、クリエイティブ・コモンズの表示（CC BY）で提供されています。利用するときは日本図書館協会の出典を示してください。

## ライセンス

このリポジトリのコードのライセンスは [MIT](LICENSE.md) です。データには適用されません。データの利用条件は、出典の説明を確認してください。
