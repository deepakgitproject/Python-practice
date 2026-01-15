# import pandas as pd
# from sklearn.model_selection import train_test_split, KFold, cross_val_score
# from sklearn.linear_model import LinearRegression
# import matplotlib.pyplot as plt

# # Load dataset
# data = pd.read_csv(r'C:\A Computer Main\main\all work\vs-studio-saves\py\datasets\canada_per_capita_income (1).csv')

# # Train/Test split
# train_x, test_x, train_y, test_y = train_test_split(
#     data[['year']], data['per capita income (US$)'], test_size=0.2, random_state=0
# )

# # Initialize model
# model = LinearRegression()

# # Fit model
# model.fit(train_x, train_y)

# # Predict on test set
# predictions = model.predict(test_x)
# print("Test Set Predictions:")
# print(predictions)

# # Predict on new data
# print("Prediction for year 2020:")
# print(model.predict([[2020]]))

# # Cross-validation
# kf = KFold(n_splits=5, shuffle=True, random_state=123)
# cv_scores = cross_val_score(model, data[['year']], data['per capita income (US$)'], cv=kf)

# print("Cross-validation scores:", cv_scores)
# print("Mean CV score:", cv_scores.mean())







import pandas as pd 
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split,KFold,cross_val_score
import matplotlib.pyplot as plt

data = pd.read_csv(r'C:\A Computer Main\main\all work\vs-studio-saves\py\datasets\canada_per_capita_income (1).csv')

#initialize model
model = LinearRegression()

#spliting the data set

data.dropna(inplace = True)
train_x,train_y,test_x,test_y = train_test_split(data[['year']],data[['per capita income (US$)']])

model.fit(train_x,train_y)

predict = model.predict(test_x)
print(predict)
print(model.predict([2020]))

plot1 = plt.scatter(data['year'],data['per capita income (US$)'])
plt.xlabel('year')
plt.ylabel('per capita income (US$)')
plt.plot(data['year'],model.predict(data[['year']]),color = 'red')
plt.show()