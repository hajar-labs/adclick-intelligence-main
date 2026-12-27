<<<<<<< HEAD
#!/usr/bin/env python3
"""Publie dans PostgreSQL les résultats ML déjà calculés par train_model.py.

Lit les trois jeux de métriques écrits dans HDFS (<HDFS_URL>/indicators/model_*) et les publie dans
les tables model_comparison, model_tuning et model_final, que lit l'onglet « Modèles » du dashboard.
Aucun réentraînement : ce job ne fait que relire et copier les résultats (quelques secondes).

Lancement (voir README) :
    docker compose run --rm spark-job --driver-memory 512m /app/batch/publish_model_results.py
"""
import argparse
import os

from pyspark.sql import SparkSession
from postgres import save_to_postgres

TABLES = ["model_comparison", "model_tuning", "model_final"]


def main():
    hdfs = os.getenv("HDFS_URL", "hdfs://namenode:9000")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--metrics-dir", default=hdfs + "/indicators")
    args = ap.parse_args()

    spark = SparkSession.builder.appName("adclick-publish-model-results").getOrCreate()
    spark.sparkContext.setLogLevel("WARN")
    for name in TABLES:
        df = spark.read.parquet("%s/%s" % (args.metrics_dir, name))
        print("\n=== %s (%d lignes) ===" % (name, df.count()))
        df.show(truncate=False)
        save_to_postgres(df, name)
    spark.stop()


if __name__ == "__main__":
=======
#!/usr/bin/env python3
"""Publie dans PostgreSQL les résultats ML déjà calculés par train_model.py.

Lit les trois jeux de métriques écrits dans HDFS (<HDFS_URL>/indicators/model_*) et les publie dans
les tables model_comparison, model_tuning et model_final, que lit l'onglet « Modèles » du dashboard.
Aucun réentraînement : ce job ne fait que relire et copier les résultats (quelques secondes).

Lancement (voir README) :
    docker compose run --rm spark-job --driver-memory 512m /app/batch/publish_model_results.py
"""
import argparse
import os

from pyspark.sql import SparkSession
from postgres import save_to_postgres

TABLES = ["model_comparison", "model_tuning", "model_final"]


def main():
    hdfs = os.getenv("HDFS_URL", "hdfs://namenode:9000")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--metrics-dir", default=hdfs + "/indicators")
    args = ap.parse_args()

    spark = SparkSession.builder.appName("adclick-publish-model-results").getOrCreate()
    spark.sparkContext.setLogLevel("WARN")
    for name in TABLES:
        df = spark.read.parquet("%s/%s" % (args.metrics_dir, name))
        print("\n=== %s (%d lignes) ===" % (name, df.count()))
        df.show(truncate=False)
        save_to_postgres(df, name)
    spark.stop()


if __name__ == "__main__":
>>>>>>> 4eae73b5b459d6aa44c5851c1b6fbd046eb1d322
    main()