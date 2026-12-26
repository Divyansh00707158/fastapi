from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator
from typing import List,Dict,Optional,Annotated

#field validator is used for performing data validation in a single field
#mode is by default after

class Patient(BaseModel):

    name:str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str,str]

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        valid_domains=['hdfc.com','icici.com']
        domain_name=value.split('@')[1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')

        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age) 
    print("updated")

patient_info={'name':'Nitish','email':'absc@hdfc.com','age':30,'weight':75.2,'married':True,'allergies':['pollen','dust'],'contact_details':{'email':'abc@gmail.com','phone':'345424'}}
p=Patient(**patient_info)#validation ->type coersion
update_patient_data(p)   