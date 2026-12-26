# ビルドと更新

データセットの概要は [README.md](README.md) にあります。ここにはこのリポジトリでデータセットをビルド・更新する手順を書きます。

## ビルド

```bash
git clone https://github.com/queria-io/dataset-shared.git shared  # 更新は git -C shared pull
uv sync
scripts/build.sh   # fdl clone → python main.py → fdl commit
```

公開せずに手元で確かめるときは、取得のあとに `uv run dbt build --profiles-dir ci` を実行します。`target/jla.duckdb` にできます。

```bash
uv run python -c "from pipelines.ndc import download_ndc; download_ndc()"
uv run dbt build --profiles-dir ci
PYTHONPATH=. uv run --with pytest pytest pipelines
```

## 取得

`pipelines/ndc.py` が、日本図書館協会の配布ページにある Turtle（RDF）の ZIP を取得し、分類項目ごとに 1 行の NDJSON にします。配布ファイルはほとんど更新されないので、定期の実行はありません。ファイルが新しくなったときは、`URL` を直すか、Apply を手動で実行します。
