import numpy as np

marks = np.array([[70, 80, 90],
                 [60, 75, 85],
                 [88, 92, 79],
                 [55, 65, 70]
])

print("Marks Array:")
print(marks)

print("\nShape:", marks.shape)
print("Data Type:", marks.dtype)
print("Size:", marks.size)

print("\nFirst Two Students and Last Subject:")
print(marks[:2, -1]) 

# Axis 1 calculates across columns (per student), Axis o calculates down rows(per subject)
student_avg = np.mean(marks, axis=1)
subject_avg = np.mean(marks, axis=0)

print("\nStudent Averages:", np.round(student_avg, 2))
print("Subject Averages:", np.round(subject_avg, 2))

grace_marks = marks + 5
print("\nMarks After Adding Grace Marks:")
print(grace_marks)

weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)
print("\nWeighted scores:")
print(np.round(weighted_scores, 2))

arr = np.arange(12).reshape(3, 4)
print("\nReshaped Array (3 * 4):")
print(arr)

      
