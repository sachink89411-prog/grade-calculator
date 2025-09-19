def calculate_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else: return 'F'
    # Get input from user
    user_score = float(input("Enter your score (0-100): "))
    if 0 <= user_score <= 100:
        grade = calculate_grade(user_score)
        print(f"Your grade is: {grade}")
    else:
       print("Please enter a valid score between 0 and 100.")
       
