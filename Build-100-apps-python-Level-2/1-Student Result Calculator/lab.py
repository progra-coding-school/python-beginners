def get_student_details():
 name=input("please enter your name")
 math_mark=int(input("please enter your math mark"))
 science_mark=int(input("please enter your science mark"))
 english_mark=int(input("please enter your english mark"))
 return name,math_mark,english_mark,science_mark

my_name,maths_mark,english_mark,science_mark=get_student_details()

print("name is",my_name)
print("My math mark is",maths_mark)
print("My english mark is",english_mark)
print("My science mark is",science_mark)

def calculation_total(math_mark,science_mark,english_mark):
 total=math_mark+science_mark+english_mark
 return total

total_marks=calculation_total(science_mark,english_mark,maths_mark)
print("total marks:",total_marks)

def calculate_total_percentage(total):
  percentage=(total/300)*100
  return percentage

total_percentage=calculate_total_percentage(total_marks)
print("my total percentage:",total_percentage)

if science_mark<35 or math_mark or english_mark:
 print("Fail")

elif percentage>=90:
  grade= "A+"

elif percentage>=80:
  grade= "A"

elif percentage>=70:
  grade= "B"

elif percentage>=60:
  grade= "C"

else:
  grade= "D"
return grade, "pass"

def display_report(name,total,percentage,grade,result):
  print("/n--- STUDENT RESULT REPORT---")
  print("student",name)
  print("Total",total"/300")
  print("percentage",percentage)
  print("Grade",grade)
  print("result",result)


def main():
  name,maths,science,english=get_student_details
  total=calculation_total(maths,science,english)
  percentage=calculate_total_percentage