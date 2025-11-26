# %%
import pandas as pd
import numpy as np
from scipy.optimize import linprog
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split, cross_validate
from sklearn.metrics import mean_squared_error
# %%
df = pd.read_csv('./../data/t17_8mod.csv')
df
# %%
X = df.iloc[:,:-5].to_numpy()
y = df.iloc[:,-1].to_numpy()
# %%
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, shuffle=False)
# %%
model = LinearRegression()
scoring = "neg_root_mean_squared_error"
scores = cross_validate(model, X_train, y_train, scoring=scoring, return_estimator=True)
scores
# %%
model.fit(X_train, y_train)
print(df.columns[:-5])
print(model.coef_)
print("Test set RMSE:", mean_squared_error(y_test, model.predict(X_test), squared=False))
print("Mean validation RMSE:", -scores["test_score"].mean())
print(y_test, model.predict(X_test))

c = model.coef_
A_ub = np.array([])
b_ub = np.array([])
A_eq = np.array([])
b_eq = np.array([])