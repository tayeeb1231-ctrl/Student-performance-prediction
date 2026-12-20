from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import pandas as pd


def train_model():

    data = pd.read_csv("dataset/student_data.csv")

    x = data[['study_hour', 'attendance', 'previous_marks']]
    y = data['final_marks']

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(x_train, y_train)

    y_pred = model.predict(x_test)

    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    metrics = {
        "MAE": mae,
        "MSE": mse,
        "R2": r2
    }

    return model, data, x_test, y_test, y_pred, metrics


def predict_marks(model, study_hour, attendance, previous_marks):

    new_student = pd.DataFrame({
        'study_hour': [study_hour],
        'attendance': [attendance],
        'previous_marks': [previous_marks]
    })

    prediction = model.predict(new_student)

    return round(prediction[0], 2)