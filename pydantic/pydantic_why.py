
#no type validation
#no data validation
def insert_patient_data(name: str,age: int):

    if type(name)==str and type(age)==int:
        if(age<0):
            raise ValueError("age cannot be negative")
        else:
            print(name)
            print(age)
            print("inserted into database")

    else:
        raise TypeError("Incorrect data")


def update_patient_data(name: str,age: int):

    if type(name)==str and type(age)==int:
        if(age<0):
            raise ValueError("age cannot be negative")
        else: 
            print(name)
            print(age)
            print("inserted into database")

    else:
        raise TypeError("Incorrect data")

insert_patient_data("nitish",30)

#this manual specification is correct but not scalable 
#pydantic solve this problem