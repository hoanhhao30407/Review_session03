students = [
   {"name": "An", "score": 8},
   {"name": "Bình", "score": 7},
   {"name": "Chi", "score": 9}
]

# In tên và điểm
for s in students:
    print(s["name"], "-", s["score"])

# Tính điểm trung bình
total = 0
for s in students:
    total += s["score"]
avg = total / len(students)
print("Điểm trung bình:", avg)

# Học sinh có điểm cao nhất
max_score = students[0]["score"]
top_student = students[0]
for s in students:
    if s["score"] > max_score:
        max_score = s["score"]
        top_student = s
print("Học sinh điểm cao nhất:", top_student["name"], "-", top_student["score"])
