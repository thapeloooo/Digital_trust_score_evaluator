Full_name = input(str("What is your name?: "))
Age = input(str("How old are you?: "))
Username = input(str("Create username: "))
Email_address = input(str("What is your email address?: "))
City = input(str("Where are you from?: "))
Phone_number = input(str("What is your phone number?: "))
Monthly_income = input(str("How much do you make?:"))
Tax_percent = input(str("What is your monthly tax percentage?: "))
Savings_percent = input(str("what is your savings percentage per month?: "))
Total_expenses = input(str("What are your total expenses?: "))


Monthly_income = float(Monthly_income)
Tax_percent = float(Tax_percent)
Savings_percent = float(Savings_percent)
Total_expenses = float(Total_expenses)
Age = int(Age)

Full_name = Full_name.strip()
Full_name_title = Full_name.title()
Name_length = (len(Full_name_title)) 
Username = Username.strip()
Username_upper = Username.upper()
Email_address = Email_address.strip()
City = City.strip()
City_title = City.title()
Formatted_phone_number = Phone_number[0:3]+"-"+Phone_number[3:6]+"-"+Phone_number[6:10]
First_name = Full_name_title.split()[0]
Last_name = Full_name_title.split()[-1]
initials = First_name[0]+"."+Last_name[0]
Email_domain = Email_address.split("@")[-1]
Tax_percent = round(Tax_percent)
Savings_percent = round(Savings_percent)  

Tax_amount = (Tax_percent/100)* Monthly_income
Savings_amount = (Savings_percent/100) * Monthly_income
Yearly_expenses = Total_expenses * 12
Daily_expenses = Total_expenses/30
Yearly_income = Monthly_income * 12
Daily_savings = Savings_amount/30
Yearly_tax = Tax_amount*12


if Age >= 18:
    print(F"You are signed up")
elif Age < 18:
    print(f"YOU ARE TOO YOUNG!!!")
elif Age <= 0:
    print(f"nigga what?")
else :
    print(F"You must be 18+ to sign up.")

if Full_name == " ":
    print(f"Missing information!!")

else :
    print(f"Full name entered")

if Username == " ":
    print(f"Skyf username!")
else :
    print(f"sho fede")

if Username == Username[0:4]:
    print(f"Too short")
else:
    print(f"")

if Full_name == Full_name[0:1]:
    print(f"Too short!!!!!!!!")
else:
    print(F"")


print(f"""  

DIGITAL TRUST REPORT
---------------------------------------------------------------------
Name            : {First_name}.
Last name       : {Last_name}.
initials        : {initials}.
City            : {City_title}.
Username        : {Username_upper}.
Email domain    : {Email_domain}.
Phone Number    : {Formatted_phone_number}.
Name length     : {Name_length} characters.

Financial analysis
----------------------------------------------------------------------
Monthly income  : {Monthly_income}
Yearly income   : {Yearly_income}
Tax amount      : {Tax_amount}
Yearly tax      : {Yearly_tax}
Savings amount  : {Savings_amount}
Daily savings   : {Daily_savings}
Total expenses  : {Total_expenses}
Daily expenses  : {Daily_expenses}







""")
 

