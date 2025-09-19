# grade-calculator
# 🎓 Grade Calculator 📊

Welcome to the **Grade Calculator** – a simple Python script to calculate your letter grade based on your test score! 🧠💯

---

## 🛠️ How It Works

This script takes a number input between `0` and `100` and returns a letter grade based on the following scale:

| 📈 Score Range | 🎯 Grade |
|---------------|----------|
| 90 - 100      | 🅰️ A     |
| 80 - 89       | 🅱️ B     |
| 70 - 79       | 🅾️ C     |
| 60 - 69       | 🔤 D     |
| 0 - 59        | ❌ F     |

---

## 🚀 How to Use

1. 🐍 Make sure you have **Python** installed on your system.
2. 📝 Copy the code below into a `.py` file (e.g., `grade_calculator.py`).
3. ▶️ Run the script in your terminal or IDE.
4. 🔢 Enter your score when prompted.
5. 🎉 Get your grade instantly!

```python
def calculate_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

try:
    user_score = float(input("Enter your score (0-100): "))
    if 0 <= user_score <= 100:
        grade = calculate_grade(user_score)
        print(f"Your grade is: {grade}")
    else:
        print("Please enter a valid score between 0 and 100.")
except ValueError:
    print("Invalid input. Please enter a numeric value.")
✅ Features
📥 User-friendly input prompt

📏 Validates score range (0-100)

🧮 Converts numeric score to letter grade

⚠️ Handles invalid (non-numeric) input gracefully

🧪 Example
csharp
Copy code
Enter your score (0-100): 85  
Your grade is: B
