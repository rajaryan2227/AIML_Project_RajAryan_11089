# Practical 28: Bias-Variance Tradeoff
# Goal: Show how model complexity (tree depth) affects
# training accuracy and test accuracy.
 
# Step 1: Install the libraries (only once, run in terminal)
# pip install pandas scikit-learn matplotlib
 
# ---- Step 2: Create the dataset ----
from sklearn.datasets import make_classification
 
# 200 students, 2 features, Pass/Fail label.
# flip_y=0.15 adds random noise so the data is not perfectly separable.
X, y = make_classification(n_samples=200, n_features=2, n_informative=2,
                           n_redundant=0, n_clusters_per_class=1,
                           flip_y=0.15, random_state=42)
 
# ---- Step 3: Split into training and testing data ----
from sklearn.model_selection import train_test_split
 
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)
 
# ---- Step 4: Train trees of different complexity and compare ----
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
 
print("Depth | Train Acc | Test Acc | Gap")
for depth in range(1, 16):  # try depths 1 to 15
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)
 
    train_acc = accuracy_score(y_train, model.predict(X_train)) * 100
    test_acc = accuracy_score(y_test, model.predict(X_test)) * 100
    gap = train_acc - test_acc  # a large gap means overfitting
 
    print(f"{depth:5d} | {train_acc:8.1f}% | {test_acc:7.1f}% | {gap:5.1f}")
 
# ---- Step 5: Plot the results (optional) ----
import matplotlib.pyplot as plt
 
depths = list(range(1, 16))
train_scores, test_scores = [], []
for depth in depths:
    m = DecisionTreeClassifier(max_depth=depth, random_state=42).fit(X_train, y_train)
    train_scores.append(accuracy_score(y_train, m.predict(X_train)) * 100)
    test_scores.append(accuracy_score(y_test, m.predict(X_test)) * 100)
 
plt.plot(depths, train_scores, marker='o', label='Training accuracy')
plt.plot(depths, test_scores, marker='o', label='Test accuracy')
plt.xlabel('Tree depth (complexity)')
plt.ylabel('Accuracy (%)')
plt.title('Bias-Variance Tradeoff')
plt.legend()
plt.grid(True)
plt.savefig('bias_variance.png')
