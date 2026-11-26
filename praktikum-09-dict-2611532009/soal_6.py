schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}
busiest_day = ""
max_courses = 0

for day, courses in schedule.items():
  if len(courses) > max_courses:
    max_courses = len(courses)
    busiest_day = day

print(f"Busiest day: {busiest_day} ({max_courses} courses).")
target_course = input("Masukkan nama mata kuliah: ")
count = 0

for courses in schedule.values():
  for course in courses:
    if course.lower() == target_course.strip().lower():
      count += 1

print(f"{target_course}: {count} days.")