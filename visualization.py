import pandas as pd
import matplotlib.pyplot as pit
def study_hours_graph():
 data=pd.read_csv("dataset/student_data.csv")

 pit.scatter(data['study_hour'],data['final_marks'])

 pit.xlabel("study_hours")
 pit.ylabel("final_marks")

 pit.title("study hours vs final marks")

 pit.grid(True)
 pit.show()

def actual_vs_predicted(y_test,y_pred):
    pit.scatter(y_test,y_pred)

    pit.xlabel("Actual Marks")
    pit.ylabel("Predicted Marks")
    pit.title("Actual vs Predicted Marks")

    pit.plot(
       [min(y_test),max(y_test)],
       [min(y_test),max(y_test)],
       linestyle='--'
    )

    pit.grid(True)
    pit.show()

   