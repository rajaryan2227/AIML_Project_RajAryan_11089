# Practical 30: Loan Approval Classifier
# Goal: Use a rule-based classifier to approve or reject loans,
# then evaluate it with precision, recall, and F1-score.
 
# Step 1: Install the libraries (only once, run in terminal)
# pip install pandas scikit-learn
 
import pandas as pd
 
# ---- Step 2: Create the loan dataset ----
data = {
    'Income':      [25, 30, 45, 60, 80, 35, 50, 90, 28, 70, 40, 55, 22, 85, 48, 33],
    'CreditScore': [580, 600, 680, 720, 760, 640, 700, 780, 590, 650, 630, 710, 560, 790, 660, 610],
    'Approved':    [0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0]   # actual decision, 1 = Yes
}
df = pd.DataFrame(data)
 
# ---- Step 3: Define the rule-based classifier ----
def predict_loan(income, credit):
    if income >= 40 and credit >= 650:  # both conditions must be met
        return 1                        # Approve
    return 0                            # Do not approve
 
# Apply the rule to every applicant
df['Predicted'] = [predict_loan(i, c) for i, c in zip(df['Income'], df['CreditScore'])]
print(df)
 
# ---- Step 4: Build the confusion matrix and pick out TP, TN, FP, FN ----
from sklearn.metrics import confusion_matrix
 
y_true = df['Approved']   # actual decisions
y_pred = df['Predicted']  # rule's decisions
 
cm = confusion_matrix(y_true, y_pred)
TN, FP, FN, TP = cm.ravel()
print("TP =", TP, " TN =", TN, " FP =", FP, " FN =", FN)
 
# ---- Step 5: Calculate precision, recall, and F1-score ----
precision = TP / (TP + FP)
recall = TP / (TP + FN)
f1 = 2 * precision * recall / (precision + recall)
 
print("Precision: %.2f" % precision)
print("Recall:    %.2f" % recall)
print("F1-score:  %.2f" % f1)
 
# ---- Step 6: Check with scikit-learn (optional) ----
from sklearn.metrics import precision_score, recall_score, f1_score
 
print("Check with sklearn:",
      round(precision_score(y_true, y_pred), 2),
      round(recall_score(y_true, y_pred), 2),
      round(f1_score(y_true, y_pred), 2))
