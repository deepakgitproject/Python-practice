import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score


data = pd.DataFrame({"hours_studied": [1, 2, 3, 4, 5], "passed": [0, 0, 1, 1, 1]})

x = data[["hours_studied"]]
y = data["passed"]

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.2, random_state=2)
model = SVC(kernel='linear', C=1.0)
model.fit(x_train, y_train)

y_pred = model.predict(x_test)

print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))
print("Accuracy Score:\n", accuracy_score(y_test, y_pred))

 