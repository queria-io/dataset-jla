"""日本図書館協会のデータパイプライン。

1. ndc: 日本十進分類法 新訂9版を取得する
2. dbt: dbt ビルド
"""

import logging

from dbt.cli.main import dbtRunner

from pipelines.ndc import download_ndc

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("pipelines")


def dbt_build():
    dbt = dbtRunner()
    for command in (["deps"], ["build"], ["docs", "generate"]):
        result = dbt.invoke(command)
        if not result.success:
            raise SystemExit(f"dbt {' '.join(command)} failed")


def main():
    logger.info("1/2: ndc (日本十進分類法 新訂9版)")
    logger.info("  %d classes", download_ndc())

    logger.info("2/2: dbt build")
    dbt_build()


if __name__ == "__main__":
    main()
