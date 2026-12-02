class_data = [ ]
choice = "yes"

while choice.lower() == "yes":
    n = input(" enter student name :")
    m1 = float(input("enter maths marks :"))
    m2 = float(input("enter science marks :"))
    avg_marks = (m1+m2)/2
    marks = [m1,m2]
    
    student_record = {
    "Name" : n , 
    "marks" : marks,
    "average" : avg_marks
    }
    
    class_data.append(student_record)
  
     
    choice = input("do you want to add another student (yes/no) : ")

print("==============================")
print("         ALL STUDENT REPORT           ")
print("      =====================             ")

highest_average = 0
topper_name = " "    

for student in class_data:
    print("student name :" , student["Name"])
    print("average :" , student["average"])
    print("__________________")
    if student["average"]>highest_average:
         highest_average = student["average"]
         topper_name = student["Name"]
        
print(f"topper : {topper_name} with highest average : {highest_average}")
    
