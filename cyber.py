# ===================
# IFYBUGSY CYBER SECURITY SYSTEM
#=======================

def welcome():

    print("=======================")
    print("IFYBUGSY SYSTEM ")    
    print(" User registration System")
    print("=========================")

def register():

    fullname = input("Full name: ")
    username = input("Username: ")
    password = input("Pasword: ")

    password_lenght = len(password)

    if password_lenght >= 8:
        strenght = "Strong password"
    else: 
        strenght = "Weak Password"

    print("\n============ USER DETAILS ===========")
    print("Full Name :", fullname)
    print("Username :", username)
    print("Password Lenght :", password_lenght)
    print("Password Status :", strenght)
    print("===========================================")

welcome()
register()