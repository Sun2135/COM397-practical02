scores = [65, 72, 88, 45, 90, 55, 78, 82]
total = sum(scores)
average = total / len(scores)

student_passed = 0
student_failed = 0

for score in scores:

    
    if score >= 60:
        student_passed +=1
    else:
        student_failed +=1

print(f"the total scores is: ", total)
print(f"the average score is: ", average)
print(student_passed, f"have passed their test.")
print(student_failed, f"have failes their test.")
