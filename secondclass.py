print("========================")
print(" MY CYBER SECURITY PASSWORD CHECKER ")
print("==========================")

password = input("Enter your password: ")

#Create Boolean variables 
has_number = False 
has_uppercase = False 
has_special = False

#check each character in the password 
for character in password:
    if character.isdigit():
        has_number = True
    
    if character.isupper():
        has_uppercase = True 

    if character in "@#$!":
        has_special = True

    #Display password information 

    print("\n Password Length:", len(password))
    print("Contains Number:", has_number)
    print("Contains Uppercase:", has_uppercase)
    print("Contains special Character:", has_special)

    #check password strenght 
    if len(password) >= 8 and has_number and has_uppercase and has_special:
        print("\n Password Strenght: STRONG")
    else:
        print("\n Password strenght: WEAK")
        print("Your password should have:")
        print("- At least 8 Characters")
        print("- At Least one number")
        print("- at least one uppercase letter")
        print("- At leat one special charater(@, #, $, !)")




    