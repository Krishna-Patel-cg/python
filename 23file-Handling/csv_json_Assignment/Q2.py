import csv 
with open("Q2.csv","w",newline="") as file:
    w=csv.writer(file)
    product=([["name","price"],["Pen", 10], ["Notebook", 50], ["Pencil", 5]])
    w.writerows(([["name","price"],["Pen", 10], ["Notebook", 50], ["Pencil", 5]]))