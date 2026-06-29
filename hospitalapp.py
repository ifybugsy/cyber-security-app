# ===================
# SAVE LIFE HOSPITALS REG FORM
#=======================

def welcome():
    print("======================")
    print(" SAVE LIFE HOSPITAL")
    print(" Patient registration System")
    print("=============================")

def register_patient():

    name = input("Enter Patient Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender (Male/female): ")
    symptoms = input("Enter Symtoms: ")

    if age >= 18:
        category = "Adult"
    else:
        category = "Child"
    
    print("\n ========== PATIENT CARD ============")
    print("Patient Name :", name)
    print("Age          :", age)
    print("Gender          :", gender)
    print("Symtoms          :", symptoms)
    print("Category         :", category)
    print("========================================")
    print("Registraton successful!")

welcome()
register_patient()