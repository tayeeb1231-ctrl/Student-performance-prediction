
import streamlit as st
import matplotlib.pyplot as plt
from main import train_model, predict_marks


st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="📊",
    layout="wide"
)


# Sidebar
st.sidebar.title("About Project")

st.sidebar.write(
    "Student Performance Prediction uses Machine Learning "
    "to estimate a student's final marks."
)

st.sidebar.write("### Technologies Used")

st.sidebar.write("- Python")
st.sidebar.write("- Pandas")
st.sidebar.write("- Scikit-learn")
st.sidebar.write("- Matplotlib")
st.sidebar.write("- Streamlit")

st.sidebar.divider()

st.sidebar.write("Model: Linear Regression")


# Load model
model, data, x_test, y_test, y_pred, metrics = train_model()


# Main heading
st.title("Student Performance Prediction")

st.write(
    "Predict student final marks using study hours, "
    "attendance and previous marks."
)

st.divider()


# Student details
st.subheader("Enter Student Details")

study_hour = st.number_input(
    "Study Hours",
    min_value=0.0,
    max_value=24.0,
    value=5.0
)

attendance = st.number_input(
    "Attendance (%)",
    min_value=0.0,
    max_value=100.0,
    value=75.0
)

previous_marks = st.number_input(
    "Previous Marks",
    min_value=0.0,
    max_value=100.0,
    value=70.0
)


if st.button("Predict Final Marks"):

    result = predict_marks(
        model,
        study_hour,
        attendance,
        previous_marks
    )

    if result < 0 or result > 100:
        st.warning(
            "The predicted marks are outside the valid range (0–100). "
            "Please check the student details."
        )
    else:
        st.success(f"Predicted Final Marks: {result:.2f}")


st.divider()


# Model performance
st.subheader("Model Performance")

col1, col2, col3 = st.columns(3)

col1.metric("MAE", round(metrics["MAE"], 2))
col2.metric("MSE", round(metrics["MSE"], 2))
col3.metric("R2 Score", round(metrics["R2"], 4))


st.divider()


# Study hours graph
st.subheader("Study Hours vs Final Marks")

fig1, ax1 = plt.subplots()

ax1.scatter(data['study_hour'], data['final_marks'])

ax1.set_xlabel("Study Hours")
ax1.set_ylabel("Final Marks")
ax1.set_title("Study Hours vs Final Marks")
ax1.grid(True)

st.pyplot(fig1)
plt.close(fig1)


st.divider()


# Actual vs predicted graph
st.subheader("Actual vs Predicted Marks")

fig2, ax2 = plt.subplots()

ax2.scatter(y_test, y_pred)

ax2.set_xlabel("Actual Marks")
ax2.set_ylabel("Predicted Marks")
ax2.set_title("Actual vs Predicted Marks")

ax2.plot(
    [min(y_test), max(y_test)],
    [min(y_test), max(y_test)],
    linestyle="--"
)

ax2.grid(True)

st.pyplot(fig2)
plt.close(fig2)


st.divider()


# Dataset preview
st.subheader("Student Dataset")

st.write("Here is the dataset used to train the model.")

st.dataframe(data)
