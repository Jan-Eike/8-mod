# %%
import pandas as pd
import numpy as np
from scipy.optimize import linprog
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split, cross_validate
from sklearn.metrics import root_mean_squared_error
# %%
df = pd.read_csv('./../data/t17_8mod.csv')
df
# %%
X = df.iloc[:,:-5].to_numpy()
y = df.iloc[:,-1].to_numpy()
# %%
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, shuffle=False)
# %%
model = Ridge(alpha=1.0)
scoring = "neg_root_mean_squared_error"
scores = cross_validate(model, X_train, y_train, scoring=scoring, return_estimator=True)
scores
# %%
model.fit(X_train, y_train)
print(df.columns[:-5])
print(model.coef_)
print("Test set RMSE:", root_mean_squared_error(y_test, model.predict(X_test)))
print("Mean validation RMSE:", -scores["test_score"].mean())
print(y_test, model.predict(X_test))

coefs = model.coef_
intercept = model.intercept_

tunable_cols = [
    'Item_Quantity', 'Item_Rarity', 'Monster_Pack_Size', 
    'More_Maps', 'More_Currency', 'More_Scarabs'
]
# %%
avg_vals = df[tunable_cols].mean().to_numpy()
budget = avg_vals.sum()
print(budget)

c = -coefs

A_ub = [np.ones(len(tunable_cols))]
b_ub = [budget]

min_vals = df[tunable_cols].min().to_numpy()
max_vals = df[tunable_cols].max().to_numpy()

# Build bounds for linprog
bounds = [(low, high) for low, high in zip(min_vals, max_vals)]

result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")

x_opt = result.x
pred_opt = model.predict([x_opt])[0]

print("Optimal settings:")
for col, val in zip(tunable_cols, x_opt):
    print(f"  {col:20s} = {val:.2f}")

print("\nPredicted Map Drops:", pred_opt)
# %%
