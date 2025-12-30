import csv
with open("students.csv","a",newline="") as file:   # newline="" avoids extra blank lines in the CSV
    writer=csv.writer(file)
    sid =input("Enter student Id : ")
    name=input("Enter student Name : ")
    course=input("Enter Course : ")
    writer.writerow([sid,name,course])
print("student data saved successfully!")