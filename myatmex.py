password=1234
balance=10000
import time
print("Welome to SBI Atm")
print("please insert the card")
print("choice1,card inserted successfully and choice2,insert the card again:")
choice=input("enter your choice:")
if choice=="1":
    print("card inserted successfully")
    print("please select the language")
    print("choice1,english and choice2,kannada:")
    lang=input("enter your choice:")
    if lang=="1":
        pin=int(input("enter the pin:"))
        if pin==password:
            print("choice1.balance enquiry and choice2.withdraw:")
            choice=input("please enter your choice:")
            if choice=="1":
                print("fetching...")
                time.sleep(5)
                print("your balance is",balance)
            elif choice=="2":
                amount=int(input("enter the amount:"))
                if amount>balance:
                    print("insufficient balance")
                elif amount%100==0:
                    print("collect the amount")
                    print("please wait...")
                    time.sleep(5)
                    print("collect the amount")
                    print("your balance is", balance - amount)
                else:
                    print("please enter valid amount")
            else:
                print("thank you!")
        else:
            print("incurrect pin try again")
    else:
        print("please select the language")
else:
    print("please insert the card again")

