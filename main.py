from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression 
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
from visualization import study_hours_graph,actual_vs_predicted
import numpy as np
import pandas as pd

print("student Perforamnce Prediction")
print("project initialized successfully")

print("numpy version",np.__version__)
print("pandas version",pd.__version__)

data=pd.read_csv("dataset/student_data.csv")

print("\nComplete dataset")
print(data)

print("\nfirst dataset")
print(data.head())

print("\nData information")
data.info()

print("\nData summary")
print(data.describe())

print("\nMissing value")
print(data.isnull().sum())

correlation =data.corr()

print("\nCorrelation matix")
print(correlation)

x=data[['study_hour','attendance','previous_marks']]
y=data['final_marks']

print("features (x):")
print(x.head())

print("\nTarget (Y):")
print(y.head())

x_train,x_test,y_train,y_test=train_test_split(
    x,y,test_size=0.2,random_state=42
)
print("Training data:",x_train.shape)
print("Testing data:",x_test.shape)

model=LinearRegression()
model.fit(x_train,y_train)
print("model training complete")

y_pred=model.predict(x_test)

print("\npredicted marks")
print(y_pred)

print("Actual marks")
print(y_test)

mae=mean_absolute_error(y_test,y_pred)
mse=mean_squared_error(y_test,y_pred)
r2=r2_score(y_test,y_pred)

print("\nModel Evalaution")
print("Mean absolute error:",mae)
print("Mean squared error:",mse)
print("r2 score:",r2)

study_hour=float(input("enter study hours: "))
attendance=float(input("enter the attendance: "))
previous_marks=float(input("enter the previous marks: "))
new_student=pd.DataFrame({
'study_hour':[study_hour],
'attendance':[attendance],
'previous_marks':[previous_marks]
})
prediction=model.predict(new_student)
print("Predicted final marsk:",round(prediction[0],2))

study_hours_graph()
actual_vs_predicted(y_test,y_pred)