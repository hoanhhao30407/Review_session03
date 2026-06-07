students = [
   {"name": "An", "score": 8.5},
   {"name": "Bình", "score": 6.0},
   {"name": "Chi", "score": 9.0},
   {"name": "Dũng", "score": 5.5}
]

passed = []
for s in students:
    if s["score"] >= 8.0:
        passed.append(s)

print("Danh sách học sinh đạt yêu cầu:", passed)
