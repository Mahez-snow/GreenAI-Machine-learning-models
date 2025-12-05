import pandas as pd
import os

Employee_details={'Employee Name': ['Mahez','Snow','Jhon','Harry potter'],
                                'Employee ID' : [110,112,114,115],
                                'Designation': ['Developer','Actor','doctor','magician']}
Data_Frame1 = pd.DataFrame(Employee_details)
print(Data_Frame1)

# Find out where script is running from
script_dir = os.path.dirname(os.path.abspath(__file__))
print("Script directory:", script_dir)

print("Current working directory:", os.getcwd())

csv_path = os.path.join(script_dir, "airlines.csv")
print("Looking for file at:", csv_path)

Data_Frame = pd.read_csv(csv_path)
print(Data_Frame)
print("Length of dataframe",len(Data_Frame))
