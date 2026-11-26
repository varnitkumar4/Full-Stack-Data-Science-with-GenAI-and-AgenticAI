from typing import TypedDict

class Person(TypedDict):

    name : str
    age : int

new_person : Person = {'name':'Ram','age':34}

print(new_person)



# yha ahr str ke badle int bhi pass kar de to error nhi ayega (class me jha pe ham str )likha hai iske liye aaya pydantic see 02 folder