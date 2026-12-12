from pyspark.sql import functions as F
from pyspark.sql.window import Window
from datetime import datetime

DQ_LOG = []   # (stage, rule, rows_affected)

def log(table, rule, n):
    DQ_LOG.append((table, rule, int(n)))
    print(f"{table:<12} | {rule:<58} | {n:>9,}")

def trim_all(df):
    """Trim every column and turn empty / 'NULL' / 'NaN' strings into real nulls."""
    return df.select([
        F.when(F.trim(F.col(c)).isin("", "NULL", "null", "NaN", "nan", "None"), None)
         .otherwise(F.trim(F.col(c))).alias(c)
        for c in df.columns])

ACC_FROM = "áàâãäéèêëíìîïóòôõöúùûüçñÁÀÂÃÄÉÈÊËÍÌÎÏÓÒÔÕÖÚÙÛÜÇÑ"
ACC_TO   = "aaaaaeeeeiiiiooooouuuucnAAAAAEEEEIIIIOOOOOUUUUCN"

def norm_text(c):
    """lower-case, strip accents, collapse repeated spaces."""
    return F.lower(F.trim(F.regexp_replace(F.translate(F.col(c), ACC_FROM, ACC_TO), r"\s+", " ")))

def to_num(c, t):  return F.expr(f"try_cast({c} as {t})")      # bad values become null
def to_ts(c):      return F.expr(f"try_to_timestamp({c})")     # bad values become null

def drop_where(df, name, rule, bad):
    """Drop rows where `bad` is true (null counts as not bad) and log how many."""
    bad = F.coalesce(bad, F.lit(False))
    log(name, rule, df.filter(bad).count())
    return df.filter(~bad)

def drop_null_keys(df, name, keys):
    cond = F.lit(False)
    for k in keys:
        cond = cond | F.col(k).isNull()
    return drop_where(df, name, f"null key ({', '.join(keys)})", cond)

def drop_dupes(df, name, subset):
    n0 = df.count()
    df = df.dropDuplicates(subset)
    log(name, f"duplicates removed on ({', '.join(subset)})", n0 - df.count())
    return df

def keep_matching(df, name, ref, key, ref_name):
    """Keep only rows whose key exists in the parent table."""
    n0 = df.count()
    df = df.join(ref.select(key).distinct(), key, "left_semi")
    log(name, f"orphans removed (no match in {ref_name})", n0 - df.count())
    return df