# Student Performance Prediction

A beginner-friendly Machine Learning project that predicts students' final marks using study hours, attendance, and previous examination marks.

The project uses Linear Regression to make predictions and includes a Streamlit web interface where users can enter student details and get predicted marks.

## Features

- Predict students' final marks.
- Interactive Streamlit web interface.
- Model performance evaluation.
- Study Hours vs Final Marks visualization.
- Actual vs Predicted Marks visualization.
- Dataset preview.
- Docker support for running the application in a container.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Docker

## Project Structure

```text
Student-performance-prediction/
│
├── dataset/
│   └── student_data.csv
│
├── app.py
├── main.py
├── visualization.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/tayeeb1231-ctrl/Student-performance-prediction.git
```

Move into the project directory:

```bash
cd Student-performance-prediction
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

The application will open in your browser. You can enter student details and get a prediction.

## Model Evaluation

The project uses Linear Regression.

The model is evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

Current model results:

| Metric | Score |
|---|---:|
| MAE | 0.9840 |
| MSE | 1.3292 |
| R² Score | 0.9947 |

## Dataset

The dataset contains the following columns:

| Column | Description |
|---|---|
| study_hour | Hours spent studying |
| attendance | Student attendance percentage |
| previous_marks | Previous examination marks |
| final_marks | Final examination marks |

## Run with Docker

Build the Docker image:

```bash
docker build -t student-performance-prediction .
```

Run the container:

```bash
docker run -p 8502:8501 student-performance-prediction
```

Open the application in your browser:

```text
http://localhost:8502
```

## Author

Md Tayeeb