# Practical 29: Accuracy from a Confusion Matrix
# Goal: Read TP, TN, FP, FN from a confusion matrix
# and calculate accuracy as a percentage.
 
# Step 1: Install the libraries (only once, run in terminal)
# pip install scikit-learn
 
from sklearn.metrics import confusion_matrix
 
# ---- Step 2: Enter the actual and predicted results ----
# 1 = Pass, 0 = Fail
y_true = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1]   # actual results
y_pred = [1, 0, 0, 1, 0, 1, 1, 0, 1, 0]   # model's predictions
 
# ---- Step 3: Build the confusion matrix ----
cm = confusion_matrix(y_true, y_pred)
print("Confusion matrix:")
print(cm)
# Rows = actual (Fail, Pass), columns = predicted (Fail, Pass)
 
# ---- Step 4: Pick out TP, TN, FP, and FN ----
TN, FP, FN, TP = cm.ravel()  # flatten the 2x2 matrix into four values
print("TP =", TP, " TN =", TN, " FP =", FP, " FN =", FN)
 
# ---- Step 5: Calculate accuracy ----
total = TP + TN + FP + FN               # total number of samples
accuracy = (TP + TN) / total * 100      # share of correct predictions
 
print("Total samples:", total)
print("Correct predictions (TP + TN):", TP + TN)
print("Accuracy:", round(accuracy, 2), "%")
 
# ---- Step 6: Check with scikit-learn (optional) ----
from sklearn.metrics import accuracy_score
 
print("Check with sklearn:", round(accuracy_score(y_true, y_pred) * 100, 2), "%")
