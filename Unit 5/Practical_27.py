# Practical 27: Student Exam Performance Prediction
# Goal: Predict Pass or Fail using Attendance and Internal marks
# with a Decision Tree classifier.
 
# Step 1: Install the libraries (only once, run in terminal)
# pip install pandas scikit-learn
 
import pandas as pd  # pandas stores data in a table (DataFrame)
 
# ---- Step 2: Create the dataset ----
data = {
    'Attendance': [45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 60, 72, 88, 40, 58],  # % present
    'Internal':   [30, 35, 40, 42, 50, 55, 60, 65, 70, 78, 85, 45, 58, 74, 28, 48],  # marks out of 100
    'Result':     ['Fail', 'Fail', 'Fail', 'Fail', 'Pass', 'Pass', 'Pass', 'Pass',
                   'Pass', 'Pass', 'Pass', 'Pass', 'Pass', 'Pass', 'Fail', 'Fail']  # the answer
}
df = pd.DataFrame(data)  # convert the dictionary into a table
print(df)                # show the table to check the data
 
# ---- Step 3: Separate features (X) and label (y) ----
X = df[['Attendance', 'Internal']]  # inputs the model learns from
y = df['Result']                    # the output we want to predict
 
# ---- Step 4: Split into training and testing data ----
from sklearn.model_selection import train_test_split
 
# 75% of the rows train the model, 25% are kept to test it.
# random_state=42 makes the split the same every time.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)
 
# ---- Step 5: Create and train the Decision Tree ----
from sklearn.tree import DecisionTreeClassifier
 
# max_depth=3 limits the tree to 3 levels of questions,
# which keeps the rules short and easy to read.
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)  # the tree learns the best yes/no splits
 
# ---- Step 6: Predict on the test data ----
y_pred = model.predict(X_test)  # model guesses Pass/Fail for unseen students
print("Actual:   ", list(y_test))  # real answers
print("Predicted:", list(y_pred))  # model's guesses
 
# ---- Step 7: Calculate accuracy ----
from sklearn.metrics import accuracy_score
 
accuracy = accuracy_score(y_test, y_pred)  # correct guesses / total guesses
print("Accuracy:", accuracy * 100, "%")
 
# ---- Step 8: Predict for a new student ----
new_student = [[68, 52]]              # 68% attendance, 52 internal marks
result = model.predict(new_student)   # model gives the predicted class
print("Prediction for new student:", result[0])
 
# ---- Step 9: Print a clear, readable version of the tree ----
def print_tree(model, feature_names, node=0, indent=""):
    tree = model.tree_
    if tree.feature[node] == -2:   # -2 means this is a final answer (leaf)
        label = model.classes_[tree.value[node][0].argmax()]
        print(indent + "=> PREDICT: " + label.upper())
        return
    name = feature_names[tree.feature[node]]
    threshold = tree.threshold[node]
    print(indent + "Q: Is " + name + " <= " + str(round(threshold, 1)) + " ?")
    print(indent + "  YES:")
    print_tree(model, feature_names, tree.children_left[node], indent + "     ")
    print(indent + "  NO:")
    print_tree(model, feature_names, tree.children_right[node], indent + "     ")
 
print_tree(model, ['Attendance', 'Internal'])
