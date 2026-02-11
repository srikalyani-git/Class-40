def grade(a,b,c,d,e):
    percentage = ((a + b + c + d + e) / 500) * 100
    print("The percentage is:", percentage)
    if percentage >= 90:
        print("Grade: A+")
    elif percentage >= 80:
        print("Grade: A")
    elif percentage >= 70:
        print("Grade: B")
    elif percentage >= 60:
        print("Grade: C")
    elif percentage >= 50:
        print("Grade: D")
    else:
        print("Grade: F")
    return percentage

mar1 = float(input("Enter marks for subject 1: "))
mar2 = float(input("Enter marks for subject 2: "))
mar3 = float(input("Enter marks for subject 3: "))
mar4 = float(input("Enter marks for subject 4: "))
mar5 = float(input("Enter marks for subject 5: "))
grade(mar1, mar2, mar3, mar4, mar5)
