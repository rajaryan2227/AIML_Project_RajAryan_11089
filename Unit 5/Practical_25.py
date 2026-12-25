# Practical 25: Naive Bayes Classifier
# Goal: Predict whether a student will Pass or Fail
# using Study Hours and Attendance.
 
# Step 1: Install the libraries (only once, run in terminal)
# pip install pandas scikit-learn
 
import pandas as pd  # pandas stores data in a table (DataFrame)
 
# ---- Step 2: Create the dataset ----
data = {
    'Study_Hours': [1, 2, 3, 4, 5, 6, 7, 8, 2, 6],     # hours studied per week
    'Attendance':  [50, 55, 60, 70, 75, 80, 90, 95, 45, 85],  # attendance in %
    'Result':      ['Fail', 'Fail', 'Fail', 'Fail', 'Pass',
                    'Pass', 'Pass', 'Pass', 'Fail', 'Pass']   # the answer (label)
}
df = pd.DataFrame(data)  # convert the dictionary into a table
print(df)                # show the table to check the data
 
# ---- Step 3: Separate features (X) and label (y) ----
X = df[['Study_Hours', 'Attendance']]  # inputs the model learns from
y = df['Result']                       # the output we want to predict
 
# ---- Step 4: Split into training and testing data ----
from sklearn.model_selection import train_test_split
 
# 70% of the rows train the model, 30% are kept aside to test it.
# random_state=42 makes the split the same every time.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)
 
# ---- Step 5: Create and train the Naive Bayes model ----
from sklearn.naive_bayes import GaussianNB
 
model = GaussianNB()           # create an empty Naive Bayes model
model.fit(X_train, y_train)    # learn from the training data
 
# ---- Step 6: Predict on the test data ----
y_pred = model.predict(X_test) # model guesses Pass/Fail for test students
print("Actual:   ", list(y_test))   # real answers
print("Predicted:", list(y_pred))   # model's guesses
 
# ---- Step 7: Calculate accuracy ----
from sklearn.metrics import accuracy_score
 
accuracy = accuracy_score(y_test, y_pred)  # correct guesses / total guesses
print("Accuracy:", accuracy * 100, "%")
 
# ---- Step 8: Predict for a new student ----
new_student = [[5, 65]]          # 5 study hours, 65% attendance
result = model.predict(new_student)  # model gives the most likely class
print("Prediction for new student:", result[0])
 
# ---- Step 9: View the probabilities (optional) ----
probs = model.predict_proba(new_student)  # chance of each class
print("Classes:", model.classes_)         # ['Fail' 'Pass']
print("Probabilities:", probs[0])         # e.g. [0.30 0.70] means 70% Pass
