balance=1000
while True:

    print("1.Deposit")
    print("2.Withdraw")
    print("3.Check Balance")
    print("4.Exit")

    a=int(input("Enter your choice(1-4) : "))

    if a==1:
        amount=int(input("Enter amount : "))
        balance+=amount
        print("Amount Deposited successfully")
    elif a==2:
        amount=int(input("Enter amount : "))
        if amount<=balance:
            balance-=amount
            print("Amount Withdrawn successfully")
        else:
            print("Insufficient Balance")
        
    elif a==3:
        print(f"Check Balance is {balance}")
    elif a==4:
        print("Exit")
        break
    else:
        print("Invalid Choice!")
    print()