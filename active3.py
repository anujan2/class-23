import array as arr
marks = arr.array('i', [97, 98, 99, 81, 45])
marks.insert(2, 87)
marks.append(35)
print("Marks array:", marks)
print("\nMarks:")
for mark in marks:
    print(mark)
