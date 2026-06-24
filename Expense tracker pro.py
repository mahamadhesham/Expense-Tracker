def show_menu():
    print("1. Add expense")
    print("2. show Expense")
    print("3. show total expense")
    print("4. search Expense")
    print("5. Exit")
def Add_expense(name,expense):
    file=open("amounts.txt","a")
    file.write(name+","+expense+"\n")
    file.close()
    return "Expense added"
def show_Expense():
    file=open("amounts.txt", "r")
    content=file.read()
    file.close()
    return content
def show_total_expense():
    file=open("amounts.txt", "r")
    lines=file.readlines()
    total=0
    for line in lines:
        parts=line.strip().split(",")
        amount=float(parts[1])
        total=total+amount
    file.close()
    return total
def search_Expense(paid):
    file=open("amounts.txt", "r")
    content=file.read()
    file.close()
    if paid in content:
        return "Found"
    else:
        return "Not found"
operations={
    "1":Add_expense,
    "2":show_Expense,
    "3":show_total_expense,
    "4":search_Expense
}
def main():
    while True:
        show_menu()
        choice=input("Choose: ")
        if choice=="5":
            print("Goodbye")
            break
        if choice not in operations:
            print("Invalid choice")
            continue
        if choice=="1":
            name=input("Enter Name: ")
            amount=input("Enter amount: ")
            result=operations[choice](name,amount)
            print(result)
        elif choice=="2":
            result=operations[choice]()
            print(result)
        elif choice=="3":
            result=operations[choice]()
            print(result)
        elif choice=="4":
            paid=input("Enter paid: ")
            result=operations[choice](paid)
            print(result)
main()