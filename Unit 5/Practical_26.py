# Practical 26: Min-Max Scaling and Standardization
# Goal: Scale the numeric features (Study_Hours and Attendance)
# using Min-Max Scaling and Standardization.
 
# Step 1: Install the libraries (only once, run in terminal)
# pip install pandas scikit-learn
 
import pandas as pd  # pandas stores data in a table (DataFrame)
 
# ---- Step 2: Create the dataset ----
data = {
    'Study_Hours': [1, 2, 3, 4, 5, 6, 7, 8, 2, 6],     # hours studied per week
    'Attendance':  [50, 55, 60, 70, 75, 80, 90, 95, 45, 85],  # attendance in %
    'Result':      ['Fail', 'Fail', 'Fail', 'Fail', 'Pass',
                    'Pass', 'Pass', 'Pass', 'Fail', 'Pass']   # label (not scaled)
}
df = pd.DataFrame(data)  # convert the dictionary into a table
print(df)                # show the table to check the data
 
# ---- Step 3: Select the numeric features ----
X = df[['Study_Hours', 'Attendance']]  # only the numbers get scaled
 
# ---- Step 4: Apply Min-Max Scaling ----
from sklearn.preprocessing import MinMaxScaler
 
minmax = MinMaxScaler()  # create the Min-Max scaler
# fit_transform learns min and max of each column, then scales to 0 to 1
X_minmax = pd.DataFrame(minmax.fit_transform(X), columns=X.columns)
print("Min-Max Scaled Data:")
print(X_minmax)
 
# ---- Step 5: Apply Standardization (with min and max displayed) ----
from sklearn.preprocessing import StandardScaler
 
# Min and max of each feature BEFORE standardization
print("Original min/max per feature:")
print(X.agg(['min', 'max']))  # 'min' row and 'max' row for each column
 
scaler = StandardScaler()  # create the standardization scaler
# fit_transform learns mean and std of each column, then centers and scales
X_std = pd.DataFrame(scaler.fit_transform(X), columns=X.columns)
 
# Min and max of each feature AFTER standardization
print("Standardized min/max per feature:")
print(X_std.agg(['min', 'max']).round(2))  # round to 2 decimal places
 
# ---- Step 6: Check the results ----
# Min-Max values should be 0 and 1.
# Standardized values should have mean 0 and std 1.
print("Min-Max  -> min:", X_minmax.min().values, " max:", X_minmax.max().values)
print("Standard -> mean:", X_std.mean().round(2).values,
      " std:", X_std.std(ddof=0).round(2).values)
 
# ---- Step 7: Compare with the original data (optional) ----
# Places original, Min-Max, and standardized values side by side
comparison = pd.concat([X, X_minmax.add_suffix('_MinMax'),
                        X_std.add_suffix('_Std')], axis=1)
print(comparison.round(2))
