transactions = []

def calculate_risk(amount, foreign, hour):
    score = 0

    # High amount rule
    if amount > 50000:
        score += 2
    elif amount > 20000:
        score += 1

    # Foreign transaction rule
    if foreign.lower() == "yes":
        score += 2

    # Night transaction rule
    if hour >= 0 and hour <= 5:
        score += 1

    # Risk classification
    if score >= 4:
        risk = "High Risk"
    elif score >= 2:
        risk = "Medium Risk"
    else:
        risk = "Low Risk"

    return score, risk

def add_transaction():
    name = input("Customer Name: ")
    amount = float(input("Transaction Amount: "))
    foreign = input("Foreign Transaction? (Yes/No): ")
    hour = int(input("Transaction Hour (0-23): "))

    score, risk = calculate_risk(amount, foreign, hour)

    transactions.append({
        "name": name,
        "amount": amount,
        "foreign": foreign,
        "hour": hour,
        "score": score,
        "risk": risk
    })

    print("✅ Transaction recorded")
    print("Risk Score:", score)
    print("Classification:", risk)

def show_statistics():
    if not transactions:
        print("No transactions available")
        return

    total = len(transactions)
    high = sum(1 for t in transactions if t["risk"] == "High Risk")
    medium = sum(1 for t in transactions if t["risk"] == "Medium Risk")
    low = total - high - medium

    highest_amount = max(transactions, key=lambda x: x["amount"])

    print("\n💳 Fraud Detection Summary")
    print("Total Transactions:", total)
    print("High Risk:", high)
    print("Medium Risk:", medium)
    print("Low Risk:", low)
    print("Highest Transaction:", highest_amount["name"], "-", highest_amount["amount"])

def menu():
    while True:
        print("\n💳 Credit Card Fraud Risk Scoring System")
        print("1. Add Transaction")
        print("2. View Statistics")
        print("3. Exit")

        choice = input("Choice: ")

        if choice == "1":
            add_transaction()
        elif choice == "2":
            show_statistics()
        elif choice == "3":
            break
        else:
            print("Invalid choice")

menu()
