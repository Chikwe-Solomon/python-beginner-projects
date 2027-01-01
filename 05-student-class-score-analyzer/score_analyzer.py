#Initializing the database
classes = [
    [
       ["John", 75], 
       ["Mary", 85],
       ["David", 90]
    ],
   
      [

      ["Peter", 45],
      ["Grace", 70],
      ["James", 90]
         
      ]    
]

#Initializing our variables 

class_index = 0
student_index = 0 
school_total_student = 0 
school_total_score = 0
school_pass_count = 0 
school_fail_count = 0

#Initializing Outer loop 

while class_index < len(classes):
   class_score = 0
   class_total_student = 0
   class_pass_count = 0 
   class_fail_count = 0 
   student_index = 0
#Initializing our inner loop(student_index)

   #Acessing the number of student thier names and scores
   
   while student_index < len(classes[class_index]):
      student_name = classes[class_index][student_index][0]
      student_score = classes[class_index][student_index][1]
         
   #Checking invalid students
      if student_score < 0 or student_score > 100:
         student_index += 1
         continue

      class_total_student +=1
      class_score += student_score
   #Checking Students that passes or failed
      
      if student_score >= 50:
         class_pass_count += 1
                  
      else:
         class_fail_count += 1

         
      student_index +=1

   #Obataining the values above which was initialized 
   school_total_student += class_total_student
   school_total_score += class_score
   school_pass_count += class_pass_count
   school_fail_count += class_fail_count
   
   

#Calculating the Class Avergae 
   if class_total_student > 0:
      class_average = class_score / class_total_student
   else:
         class_average = 0

#Calculating the school Average

   if school_total_student > 0:
      school_average = school_total_score / school_total_student
   else: 
      school_average = 0
      
   print("Class Total", class_total_student)
   print("Class Score" ,class_score)
   print("Class Average" ,class_average)
   print("Class pass Count", class_pass_count)
   print("Class fail count", class_fail_count) 
   class_index += 1

   
print("Total school students", school_total_student)
print("Total school average", school_average)
print("Total school score", school_total_score)
print("Total school student passed", school_pass_count)
print("Total school student failed", school_fail_count)