def calculate_average(scores):
    return sum(scores) / len(scores)

student_name = input("Enter student name: ")

scores = []
for i in range(3):
    score = float(input(f"Enter score {i+1}: "))
    scores.append(score)

average_score = calculate_average(scores)

print("\n--- Student Result ---")
print("Student Name:", student_name)
print("Scores:", scores)
print("Average Score:", average_score)
