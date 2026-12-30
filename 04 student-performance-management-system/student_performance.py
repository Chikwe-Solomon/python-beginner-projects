classes = [
    [
        ["John", 75],
        ["Mary", 45],
        ["David",80]
    ],
    [
        ["Peter", 60],
        ["Grace", 35],
        ["James", 90]
    
    ]
]

class_index = 0
student_index = 0
school_total_students = 0
school_total_score = 0
school_pass_count = 0 
school_fail_count = 0 
stop_processing = False 


while class_index < len(classes) and not stop_processing:
    class_total_students = 0
    class_total_score = 0 
    class_pass_count = 0 
    class_fail_count = 0 
    
    student_index = 0 

    while student_index < len(classes[class_index]):
        student_name = classes[class_index][student_index][0]
        student_score = classes[class_index][student_index][1]
        
        if student_score == -999:
            stop_processing = True
            break
            
        if student_score > 100 or student_score < 0:
            student_index += 1
            continue
            
        if student_score >= 50:
            class_pass_count +=1
            school_pass_count +=1
        else:
            class_fail_count += 1
            school_fail_count +=1
            
        class_total_students +=1
        school_total_students +=1
        class_total_score += student_score
        school_total_score += student_score
        student_index +=1
    

    if class_total_students > 0:
        class_average = class_total_score/class_total_students
    else:
        class_average = 0

        
    print("Total class number",class_index +1)
    print("Total students",class_total_students)
    print("Total score",class_total_score)
    print("Average ",class_average)
    print("student that passed",class_pass_count)
    print("students that failed",class_fail_count)
    class_index += 1
    
print("\n ===== School Report =====")
print("Total scores in school",school_total_score)
print("Number of total students in school",school_total_students)
if school_total_students > 0:
    school_average = school_total_score/ school_total_students
else:
    school_average = 0
print("School Average",school_average)
print("People that passed in school",school_pass_count)
print("People that failed in school",school_fail_count)
          






















    