students = [
   {"name": "An", "class": "Python01"},
   {"name": "Bình", "class": "Python02"},
   {"name": "Chi", "class": "Python01"},
   {"name": "Dũng", "class": "Python03"},
   {"name": "Hà", "class": "Python02"}
]

stats = {}
for s in students:
    cls = s["class"]
    if cls not in stats:
        stats[cls] = 0
    stats[cls] += 1

print(stats)
