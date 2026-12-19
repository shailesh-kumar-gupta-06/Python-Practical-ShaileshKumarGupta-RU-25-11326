# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 1
# Question Number: 1.3

students = tuple(
    (input("Roll No: "), input("Name: "),
     tuple(map(int, input("Enter 4 marks: ").split())))
    for _ in range(int(input("Number of students: ")))
)

def grade(p):
    return "A" if p >= 90 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 40 else "F"

print("\nRoll No    Name          Total    Percentage    Grade")
for roll, name, marks in students:
    total = sum(marks)
    p = total / 4
    print(f"{roll:<10} {name:<13} {total:<8} {p:<13.2f} {grade(p)}")

ranked = sorted(students, key=lambda s: sum(s[2]), reverse=True)

print("\nTopper:", ranked[0][1])
print("Lowest Scorer:", ranked[-1][1])

for i in range(4):
    avg = sum(s[2][i] for s in students) / len(students)
    print(f"Subject {i+1} Average: {avg:.2f}")

print("Passed All Subjects:", sum(min(s[2]) >= 40 for s in students))
print("Ranking:", tuple(s[1] for s in ranked))
