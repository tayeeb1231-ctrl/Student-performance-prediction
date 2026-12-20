# Student Performance Prediction

A beginner-friendly Machine Learning project that predicts students' final marks using study hours, attendance and previous marks.

The project uses Linear Regression and includes a Streamlit web interface for making predictions.

## Features

- Predict student final marks.
- Interactive Streamlit interface.
- Model performance evaluation.
- Study Hours vs Final Marks visualization.
- Actual vs Predicted Marks visualization.
- Dataset preview.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit

## Project Structure

```text
student_performance-prediction/
│
├── dataset/
│   └── student_data.csv
│
├── app.py
├── main.py
├── visualization.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd student_performance-prediction
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

## Model Evaluation

The model is evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

## Dataset

The dataset contains the following columns:

| Column | Description |
|---|---|
| study_hour | Hours spent studying |
| attendance | Student attendance percentage |
| previous_marks | Previous examination marks |
| final_marks | Final examination marks |

## Author

Md Tayeeb