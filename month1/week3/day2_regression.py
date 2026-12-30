import numpy as np
import pandas as pd
import statsmodels.api as sm

np.random.seed(42)

# Simulated: glucose vs. age (linear)
age = np.random.normal(50, 10, 60)
glucose = 80 + 0.8 * age + np.random.normal(0, 15, 60)

df = pd.DataFrame({"age": age, "glucose": glucose})

X = sm.add_constant(df["age"])
model = sm.OLS(df["glucose"], X).fit()

print(model.summary())
print("\nCoefficient (slope):", round(model.params["age"], 3))
print("p-value:", model.pvalues["age"])
print("R²:", round(model.rsquared, 3))

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, classification_report

# Simulated: diabetic (1/0) from glucose
glucose2 = np.random.normal(120, 30, 200)
prob = 1 / (1 + np.exp(-(glucose2 - 120) / 15))
y = (np.random.rand(200) < prob).astype(int)

X_log = glucose2.reshape(-1, 1)
clf = LogisticRegression()
clf.fit(X_log, y)

y_pred = clf.predict(X_log)
y_prob = clf.predict_proba(X_log)[:, 1]

print("Coefficient:", clf.coef_[0][0])
print("Intercept:", clf.intercept_[0])
print("AUC:", roc_auc_score(y, y_prob))
print(classification_report(y, y_pred))