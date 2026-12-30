student_marks = [74,71,65,69,75]
print('student marks:',student_marks)

total = sum(student_marks)
print("total marks:",total)

count = len(student_marks)
print('count:',count)

average = total/count
print("average:",average)

max_marks = max(student_marks)

print('max_marks:',max_marks)

min_marks = min(student_marks)
print("min_marks:",min_marks)

marks_average = average > 70
print('marks_average:',marks_average)
