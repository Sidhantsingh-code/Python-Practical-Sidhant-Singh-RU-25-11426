def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"

def main():
    students = []
    n = int(input("Number of students: "))
    if n <= 0: print("Enter a positive number."); return
    for i in range(n):
        print("\nStudent", i+1)
        roll, name = input("Roll number: "), input("Name: ")
        marks = tuple(float(input(f"Subject {j+1} marks (0-100): ")) for j in range(4))
        if any(m < 0 or m > 100 for m in marks):
            print("Marks must be from 0 to 100. Restart with valid marks."); return
        students.append((roll, name, marks))
    result, subject_totals = [], [0]*4
    for roll, name, marks in students:
        total, percentage = sum(marks), sum(marks)/4
        result.append((roll, name, marks, total, percentage, grade(percentage)))
        for j, mark in enumerate(marks): subject_totals[j] += mark
    ranked = sorted(result, key=lambda x:x[4], reverse=True)
    print("\nGRADEBOOK")
    for r in ranked:
        print(f"{r[0]} | {r[1]} | marks={r[2]} | total={r[3]:.1f} | {r[4]:.2f}% | Grade {r[5]}")
    print("Class topper:", max(result,key=lambda x:x[4])[1])
    print("Lowest scorer:", min(result,key=lambda x:x[4])[1])
    print("Subject averages:", tuple(round(x/n,2) for x in subject_totals))
    print("Passing all subjects:", sum(all(m>=40 for m in s[2]) for s in students))
    print("Ranked tuple:", tuple(r[1] for r in ranked))

if __name__ == "__main__": main()
