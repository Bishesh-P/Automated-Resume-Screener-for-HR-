import pandas as pd
from scipy.stats import spearmanr
from sklearn.metrics import ndcg_score

def eval_per_jd(df, score_col):
    rows = []
    for _, g in df.groupby("job_description_text"):
        if g["y"].nunique() < 2 or len(g) < 3:
            continue
        rows.append((spearmanr(g[score_col], g["y"])[0],
                     ndcg_score([g["y"].values], [g[score_col].values])))
    out = pd.DataFrame(rows, columns=["spearman", "ndcg"])
    return {"n_jds": len(out), **out.mean().round(3).to_dict()}