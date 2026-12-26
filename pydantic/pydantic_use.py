from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

#type validation using pydantic
class Patient(BaseModel):
    name: Annotated[str,Field(max_length=50,title='Name of patient',description='Give the name of patient in less than 50 chars',examples=['Nitish','Amit'])]
    age: int=Field(gt=0,lt=120)
    weight:Annotated[float,Field(gt=0,strict=True)]
    married:Annotated[bool,Field(default=False)]
    allergies:Optional[List[str]]=Field(max_length=5,default=None)
    contact_detail: Dict[str,str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('inserted')

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age) 
    print("updated")

patient_info={'name':'Nitish','age':30,'weight':75.2,'married':True,'allergies':['pollen','dust'],'contact_detail':{'email':'abc@gmail.com','phone':'345424'}}
p=Patient(**patient_info)

insert_patient_data(p)
update_patient_data(p)
