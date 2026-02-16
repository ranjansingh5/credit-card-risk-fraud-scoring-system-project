# 💳 Credit Card Fraud Risk Scoring System 

## 📌 Project Overview

The **Credit Card Fraud Risk Scoring System** is a console-based Python application that evaluates the risk level of credit card transactions using rule-based scoring.

The system analyzes:

* Transaction amount
* Whether the transaction is foreign
* Transaction time (hour)

Based on predefined rules, it assigns a **risk score** and classifies each transaction as:

* Low Risk
* Medium Risk
* High Risk

This project demonstrates practical implementation of conditional logic, data aggregation, and structured data handling using core Python.

---

## 🔗 Table of Contents

- [Features](features)
- [Risk Scoring Rules](risk-scoring-rules)
- [Technologies Used](technologies-used)
- [Project Structure](project-structure)
- [Learning Outcomes](learning-outcomes)
- [Possible Enhancements](possible-enhancements)
- [Author](author)

---

## 🚀 Features

* Add new credit card transactions
* Automatic fraud risk score calculation
* Risk classification (Low / Medium / High)
* View transaction summary statistics
* Identify highest transaction amount
* Menu-driven interactive console interface

---

## 🧠 Risk Scoring Rules

### 🔹 Transaction Amount

* Amount > 50,000 → +2 points
* Amount > 20,000 → +1 point

### 🔹 Foreign Transaction

* If "Yes" → +2 points

### 🔹 Night Transaction

* If hour between 0 and 5 → +1 point

### 🔹 Risk Classification

* Score ≥ 4 → **High Risk**
* Score ≥ 2 → **Medium Risk**
* Score < 2 → **Low Risk**

---

## 🧰 Technologies Used

* Python 
* Functions
* Lists
* Dictionaries
* Conditional statements
* Loops
* Lambda expressions
* Generator expressions

---

## 📂 Project Structure

```
fraud_risk_system.py
```

---

## 📖 Program Workflow

### Main Menu

```
1. Add Transaction
2. View Statistics
3. Exit
```

---

### Sample Input

```
Customer Name: Ranjan
Transaction Amount: 60000
Foreign Transaction? (Yes/No): Yes
Transaction Hour (0-23): 2
```

---

### Sample Output

```
✅ Transaction recorded
Risk Score: 5
Classification: High Risk
```

---

### Statistics Output Example

```
💳 Fraud Detection Summary
Total Transactions: 3
High Risk: 1
Medium Risk: 1
Low Risk: 1
Highest Transaction: Ranjan - 60000
```

---

## 📊 How Statistics Are Calculated

* Total transactions → `len(transactions)`
* Risk category counts → `sum()` with generator expressions
* Highest transaction → `max()` with lambda key function

---

## 🎯 Learning Outcomes

This project strengthens understanding of:

* Rule-based decision systems
* Risk scoring models
* Data aggregation techniques
* Working with lists of dictionaries
* Functional programming concepts (lambda, generators)
* Building simple financial security tools

---

## 🔮 Possible Enhancements

* Add file storage using CSV or JSON
* Implement input validation
* Convert to Object-Oriented Programming (OOP) design
* Add graphical dashboard using Matplotlib
* Integrate a simple machine learning fraud detection model
* Export fraud reports automatically

---

## 👨‍💻 Author

**Ranjan Singh**

📧Email: singhranjano602@gmail.com

🔗[linkedIn](https://www.linkedin.com/in/ranjan-kumar-mahato-699735354/)