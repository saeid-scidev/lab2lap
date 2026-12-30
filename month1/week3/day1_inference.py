import numpy as np
from scipy import stats

# Simulated fasting glucose: diabetic vs. non-diabetic
np.random.seed(42)
diabetic = np.random.normal(140, 25, 40)
non_diabetic = np.random.normal(95, 15, 40)

# Means
print("Mean diabetic:", round(diabetic.mean(), 2))
print("Mean non-diabetic:", round(non_diabetic.mean(), 2))

# Independent t-test
t_stat, p_val = stats.ttest_ind(diabetic, non_diabetic, equal_var=False)
print("t:", round(t_stat, 3), "p:", p_val)

# 95% CI for the difference
diff = diabetic.mean() - non_diabetic.mean()
se = np.sqrt(diabetic.var(ddof=1)/len(diabetic) + non_diabetic.var(ddof=1)/len(non_diabetic))
ci_low, ci_high = diff - 1.96*se, diff + 1.96*se
print(f"Mean diff: {diff:.2f} 95% CI: [{ci_low:.2f}, {ci_high:.2f}]")

# Effect size (Cohen's d)
pooled_sd = np.sqrt((diabetic.var(ddof=1) + non_diabetic.var(ddof=1)) / 2)
d = diff / pooled_sd
print("Cohen's d:", round(d, 3))