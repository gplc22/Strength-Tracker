workout = [
    {"name": "Dumbbell Bench Press", "sets": 3, "reps": 10, "weight_lbs": 45.0},
    {"name": "Dumbbell Row", "sets": 3, "reps": 10, "weight_lbs": 40.0},
    {"name": "Dumbbell Shoulder Press", "sets": 3, "reps": 8, "weight_lbs": 30.0},
    {"name": "Pull-ups", "sets": 3, "reps": 8, "weight_lbs": 0.0},
]

session_volume = 0

for exercise in workout:
    name = exercise["name"]
    sets = exercise["sets"]
    reps = exercise["reps"]
    weight = exercise["weight_lbs"]

    volume = sets * reps * weight
    session_volume += volume

    print(f"{name}: {sets}x{reps} @ {weight} lbs (Volume: {volume:.1f} lbs)")

print("-" * 50)
print(f"Total Session Volume: {session_volume:.1f} lbs")

print (f"First lift of the day: {workout[0]['name']}")