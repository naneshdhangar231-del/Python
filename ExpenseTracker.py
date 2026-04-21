expenses=[]
print("Welocome to Expense Tracker ")

while True:
    print("--------Menu--------")
    print("1. Add Expenses")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. Exit")
    choice=int(input("Enter Your Choice : "))
    if(choice==1):
        date=input("Enter Date Of Expenses : ")
        category=input("What Type Of Expenses You Made : ")
        description=input("Give More Details : ")
        Amount=float(input("Enter the Amount you Spent On Expenses : "))
        
        expense={
            "date":date,
            "category":category,
            "description":description,
            "amount":Amount
        }
        
        expenses.append(expense)
        print("Expenses Added SuccessFully Thank You!")
        
    elif(choice==2):
        if(len(expenses)==0):
            print("No Expenses Added yet ")
        else:
            print("This is Your All Expenses : ")
            count=1
            for exp in expenses:
                print(f"Expenses Number {count} -> {exp["date"]},{exp["category"]},{exp["description"]},{exp["amount"]} ")
                count+=1
                    
    elif(choice==3):
        total=0
        for exp in expenses:
            total=total+exp["amount"]
            
            print("Total Expenses : ",total)
         
    elif(choice==4):
        print("Thank You! For Using Our System ")
        break
    else:
        print("Invalid Choice ")            