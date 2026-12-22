from pydantic import BaseModel
from typing import List,Dict

#type validation using pydantic
class Patient(BaseModel):
    name: str
    age: int
    weight:float
    married: bool
    allergies: List[str]
    contact_detail: Dict[str,str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('inserted')

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("updated")

patient_info={'name':'Nitish','age':30,'weight':75.2,'married':True,'allergies':['pollen','dust'],'contact_details':{'email':'abc@gmail.com','phone':'345424'}}
p=Patient(**patient_info)

insert_patient_data(p)
update_patient_data(p)
