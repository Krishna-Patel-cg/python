import csv
with open("Q3.csv","a",newline="") as file:
   w=csv.writer(file)
   w.writerow([103, "Amit"])