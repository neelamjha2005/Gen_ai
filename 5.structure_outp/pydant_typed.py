from pydantic import BaseModel
from typing import Optional
class Student(BaseModel):
    name:str = "neelam"  # if we not provide the values to the name it will show bydefault values which i provide here 
    age:Optional[int] = None 
new_student = {}
# here no value is provided it wiil give the default value
# /coerce
# builtin validation
student = Student(**new_student)

print(student) 
#  if i use the integer or any other data types instead of string it will through an error ==so it hel in validation typed not 







