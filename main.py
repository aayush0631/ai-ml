import numpy as np

# Rows = students, Columns = subjects
marks = np.array([
    [78, 85, 90, 88],
    [92, 88, 84, 91],
    [70, 75, 80, 72],
    [88, 90, 92, 94],
    [60, 65, 70, 68]
])

# ------------------ BASIC ------------------
print("Dimension:", marks.ndim)
print("Type:", type(marks))
print("Shape:", marks.shape)

# ❌ WRONG: marks[:,0] → this is Math, not Science
# ✔️ Science is column index 1
print("Science marks:", marks[:, 1])


# ------------------ DATATYPE ------------------
newarray = marks.astype(float)
print("With grace:", newarray + 0.5)


# ------------------ COPY vs VIEW ------------------
copyarr = marks.copy()
viewarr = marks.view()

marks[0, 0] = 100

print("Altered marks:\n", marks)
print("Copy marks:\n", copyarr)   # ❌ unchanged
print("View marks:\n", viewarr)   # ✔️ changed


# ------------------ SHAPE ------------------
rows, column = marks.shape
print("No of students:", rows, "No of subjects:", column)


# ------------------ RESHAPE ------------------
# ❌ Your reshape (4,5) works but changes structure
reshape_marks = marks.reshape(4, 5)
print("Reshaped (4x5):\n", reshape_marks)


# ------------------ ITERATING ------------------
# ✔️ Cleaner way
for i, x in enumerate(marks, start=1):
    print(f"Student {i} marks:", x)

# Each element
for x in np.nditer(marks):
    print("Each mark:", x)


# ------------------ CONCATENATE ------------------
new_students = np.array([
    [75, 80, 85, 82],
    [90, 92, 88, 91]
])

# ✔️ Add students (row-wise)
marks_with_newstudent = np.concatenate((marks, new_students), axis=0)
print("After adding students:\n", marks_with_newstudent)


# ------------------ STACKING ------------------
# ❌ Your student array shape wrong → must be (1,4)
student = np.array([[1, 2, 3, 4]])
marks_with_newstudent = np.vstack((marks, student))
print("After vstack:\n", marks_with_newstudent)

# ✔️ Adding new subject
subject = np.array([[1], [2], [3], [4], [5]])
marks_with_new_subject = np.hstack((marks, subject))
print("After adding subject:\n", marks_with_new_subject)


# ------------------ SPLIT ------------------
splitted_array = np.array_split(marks, 2)
print("First half:\n", splitted_array[0])
print("Second half:\n", splitted_array[1])

# Split columns
print("Column split:\n", np.array_split(marks, 2, axis=1))


# ------------------ SORT ------------------
# ❌ You wrote marks.sort (wrong)
# ✔️ Either:
print("Sorted array:\n", np.sort(marks))

# OR in-place:
# marks.sort()


# ------------------ SEARCH ------------------
print("Indices where marks = 90:", np.where(marks == 90))


# ------------------ FILTER ------------------
# ❌ marks > 5 is useless (all true)
# ✔️ meaningful filters:

print("Marks > 85:\n", marks[marks > 85])

# Students with average > 80
avg = np.mean(marks, axis=1)
print("Students avg > 80:\n", marks[avg > 80])

# Students with any subject < 70
print("Weak students:\n", marks[np.any(marks < 70, axis=1)])