# attendence=int(input("enter your attendence"))
# if attendence>70:
#     print("you will allow for exam")
# else:
#     print("you will not")
# marks=int(input("enter your marks"))
# if marks>35:
#     print("D grade")
# elif marks>40:
#     print("B grade")    
# else:
#     print("you will fail") 
# #########3   
# username=input("enter your username")
# password=input("enter your password")
# if username=="dinu@123" and password=="siva@123":
#     print("login succesfully")
# else:
#      print("login failed")
##################
# number=int(input("enter the number"))
# if number>1:
#     print(number, "is postive")
# elif number==0:
#     print(number ,"is zero")
# else:
#     print(number, "is negitive")
 ####################        
# c1=int(input("how much chocolates can buy"))
# c2=int(input("how much chocolates can buy"))
# if c1==10:
#     print("price is",c1*3)
# else:
#     print("price is",c2*5)
 #########
# name=input("enter your character").lower()
# if name in "a,e,i,o,u":
#     print("its vowels")
# elif name.isalpha():
#     print("consonants")
# elif name.isdigit():
#     print("digits")
# else:
#     print("symbols")            
# ############
num1=int(input("enter the 1st number"))
num2=int(input("enter the 2nd number"))
num3=int(input("enter the 3rd number"))
if num1>num2 and num1>num3:
    print(num1,"is the highest")
elif num2>num3 and num2>num1:
    print(num2,"is the highest")
else:
    print(num3,"is highest")    