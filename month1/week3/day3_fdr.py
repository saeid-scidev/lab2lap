import numpy as np
from scipy import stats
from statsmodels.stats.multitest import multipletests

np.random.seed(42)

# 1000 tests, all under the null (no real effect)
p_values = np.random.uniform(0, 1, 1000)

print("Total tests:", len(p_values))
print("p < 0.05 (naive):", (p_values < 0.05).sum())

alpha = 0.05
bonf_threshold = alpha / len(p_values)
print("Bonferroni threshold:", bonf_threshold)
print("Significant (Bonferroni):", (p_values < bonf_threshold).sum())


reject, p_adj, _, _ = multipletests(p_values, alpha=0.05, method="fdr_bh")
print("Significant (BH FDR):", reject.sum())
print("Min adjusted p:", p_adj.min())

np.random.seed(42)
p_null = np.random.uniform(0, 1, 950)
p_signal = stats.norm.sf(np.random.normal(3, 1, 50))  # shifted → small p
p_all = np.concatenate([p_null, p_signal])

print("\nWith 50 true signals:")
print("Naive p<0.05:", (p_all < 0.05).sum())
print("Bonferroni:", (p_all < 0.05/len(p_all)).sum())
reject, p_adj, _, _ = multipletests(p_all, alpha=0.05, method="fdr_bh")
print("BH FDR:", reject.sum())