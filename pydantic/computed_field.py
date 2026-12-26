from pydantic import BaseModel,EmailStr,computed_field
from typing import List,Dict

class Patients(BaseModel):

    name:str
    email: EmailStr
    age :int
    weight :float #kg
    height :float #mtr
    married: bool
    allergies:List[str]
    contact_details:Dict[str,str]

    @computed_field
    @property
    def bmi(self)-> float:
        b=round(self.weight/(self.height**2),2)
        return b

def update_patient_data(patient: Patients):
    print(patient.name)
    print(patient.age) 
    print(patient.bmi)
    print("updated")
 
patient_info={'name':'Nitish','email':'absc@hdfc.com','age':70,'weight':75.2,'height':1.72,'married':True,'allergies':['pollen','dust'],'contact_details':{'email':'abc@gmail.com','emergency':'345424'}}
p=Patients(**patient_info)
update_patient_data(p)   
