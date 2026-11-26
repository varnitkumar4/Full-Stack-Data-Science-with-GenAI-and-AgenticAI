from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class Student(BaseModel):

    name :str = 'Varnit'                 # it is default value 
    age : Optional[int] = None
    email : EmailStr                     # build in validation 
    cgpa : float= Field(gt=0, lt=10, default=5)     # kuch range define kar sakte hai Field ke help se 


new_student = {'age':'54','email':'abc@gmail.com','cgpa':9}  # chahiye in par vej rhe hai str pydantic automatically conver kar dega int me isko type corsing bolte hai 
# new_student = {'name' : "Varnit"} 

student = Student(**new_student)

student_dict = dict(student)

print(student_dict['age'])

# print(student)
#print(student.name)
#print(student.age)

# pydantic me ham agar str ke badle int vejemge to error through karega (to ye data validate kar rha hai)


# Basic example
# Default values
# Optional fields
# Coerce
# Builtin validation
# Field Function -> default values, constraints, description, regex
# expressions
# Returns pydantic object -> convert to json/dict