from pydantic import BaseModel

class Address(BaseModel):

    city:str
    state: str
    pincode: str

class Patient(BaseModel):

    name:str
    gender: str
    age: int
    address: Address

address_dict={'city':'kanpur','state':'uttar pradesh','pincode':'208014'}
address_object=Address(**address_dict)

patient_dict={'name':'divyansh','gender':'male','age':19,'address':address_object}
patient_object=Patient(**patient_dict)
print(patient_object)

