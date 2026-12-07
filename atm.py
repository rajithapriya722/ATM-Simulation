print("================================")
print("WELCOME TO ATM")
print("please enter your card")

pin=int(input("enterr your pin"))

#########step2  pin verification
correct_pin=1234
if pin==correct_pin:
    print("Login Successful")
    ##########step 3   ATM menu######
    print("========= ATM MENU==========")
    balance=20000
    while True:
        print("1.check balance")
        print("2.withdraw")
        print("3.deposit")
        print("4.exit")
        choice=int(input("enter the choice:"))
        if choice==1:
            print("your balance is:",balance)
            ##########withdraw##
        elif choice ==2:
            amount=int(input("enter amount to  withdraw"))
            if amount<=0:
                print("invalid amount")

            elif amount>balance:
                print("insufficient balance")
            else:
                balance=balance-amount
                print("withdaw successfully")
                print("your balace is:",balance)
            ######### deposit ######
        elif choice==3:
            
            amount=int(input("enter the amount want to deposit"))
            if amount<=0:
                print("invalid amount")
            else:
                balance=balance+amount
                print("deposit successfully")
                print("your balance is:",balance)
        elif choice==4:
            print("invalid choice")
            break


else:
    print("Incorrect pin")

