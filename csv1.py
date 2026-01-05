import csv
import pandas as pd
fields = ['NAME', 'BRANCH', 'YEAR', 'CGPA']
rows = [{'NAME': 'Nikhil', 'BRANCH': 'COE', 'YEAR': 2, 'CGPA': 9.0 },
        {'NAME': 'Sanchit', 'BRANCH': 'COE', 'YEAR': 2, 'CGPA': 9.1},
        {'NAME': 'Aditya', 'BRANCH': 'IT', 'YEAR': 2, 'CGPA': 9.3  },
        {'NAME': 'Sagar', 'BRANCH': 'SE', 'YEAR': 1, 'CGPA': 9.5   },
        {'NAME': 'Prateek', 'BRANCH': 'MCE', 'YEAR': 3, 'CGPA': 7.8},
        {'NAME': 'Sahil', 'BRANCH': 'EP', 'YEAR': 2, 'CGPA': 9.1   }]
filename = "student_dict.csv"
with open(filename, 'w', newline='') as csvfile:
    csvwriter = csv.DictWriter(csvfile, fieldnames=fields)
    csvwriter.writeheader()
    csvwriter.writerows(rows)

df = pd.DataFrame(rows)
df.to_csv('output.csv', index=False)

filename = "student_dict.csv"
with open(filename, 'r') as csvfile1:
        csvreader = csv.reader(csvfile1)
        header = next(csvreader)
        for row in csvreader:
               print(row)