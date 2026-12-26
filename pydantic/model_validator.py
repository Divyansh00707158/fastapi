from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator,model_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):

    name:str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str,str]

    #validation for if age is greater than 60 there should be a emergency phone number provided
    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age >60 and 'emergency' not in model.contact_details:
            raise ValueError("Patients older than 60 must have an emergency contact")

        return model


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age) 
    print("updated")
 
patient_info={'name':'Nitish','email':'absc@hdfc.com','age':70,'weight':75.2,'married':True,'allergies':['pollen','dust'],'contact_details':{'email':'abc@gmail.com','emergency':'345424'}}
p=Patient(**patient_info)
update_patient_data(p)   