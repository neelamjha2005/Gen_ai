from typing import TypedDict

class person(TypedDict):
      name:str
      age: int
      gender:str
      employed:bool
      continent:str

new_p:person={'name':'neelam','age':34,'gender':'female','employed':True,'continent':'Asia'}
print(new_p)

