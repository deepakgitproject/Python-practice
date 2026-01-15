import pandas as pd
from sklearn import linear_model
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

data = pd.DataFrame({"house_size": [1500, 2000, 2500, 3000, 3500], "price": [300000, 400000, 500000, 600000, 700000]})

x = data[["house_size"]]
y = data["price"]

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size = 0.2, random_state=123)

model = linear_model.LinearRegression()

model.fit(x_train,y_train)

y_pred = model.predict([[1600]])

print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R^2 Score:", r2_score(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))
print("Accuracy Score:\n", accuracy_score(y_test, y_pred))