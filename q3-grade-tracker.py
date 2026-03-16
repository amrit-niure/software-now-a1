# Group Name: DAN/EXT 35
# Group Members: 
#  1: Amrit Niure (s396426)
#  2: Dipesh Wagle (s394745)
#  3: Avash Aryal (s396741)
#  4: Prabesh Shrestha (s396742)

# Ask how many students
num_students = int(input("How many students? (3-10): "))
while num_students < 3 or num_students > 10:
    num_students = int(input("Please enter a number between 3 and 10: "))

# Lists to store names and scores
names = []
scores = []

# Input names and scores
for i in range(num_students):
    name = input("Enter student name: ")
    score = float(input("Enter score (0-100): "))
    
    # Make sure score is valid
    while score < 0 or score > 100:
        score = float(input("Score must be 0-100. Enter again: "))
    
    names.append(name)
    scores.append(score)

# Function to get grade
def get_grade(score):
    if score >= 85:
        return "HD"
    elif score >= 75:
        return "D"
    elif score >= 65:
        return "C"
    elif score >= 50:
        return "P"
    else:
        return "F"

# Calculate average
average = sum(scores) / num_students

# Find highest and lowest scores
highest = max(scores)
lowest = min(scores)
highest_name = names[scores.index(highest)]
lowest_name = names[scores.index(lowest)]

# Show results
print("\nResults:")
for i in range(num_students):
    print(f"{names[i]}: {scores[i]} ({get_grade(scores[i])})")

print(f"\nClass average: {average:.2f}")
print(f"Highest score: {highest_name} ({highest})")
print(f"Lowest score: {lowest_name} ({lowest})")