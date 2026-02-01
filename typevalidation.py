from pydantic import BaseModel

class Person(BaseModel):
    name: str
    age: float

def NewerFunction(person: Person):
    print(person.name)
    print(person.age)


datanew={"name": "Alice", "age": "20.1"}
newobj=Person(**datanew)
NewerFunction(newobj)