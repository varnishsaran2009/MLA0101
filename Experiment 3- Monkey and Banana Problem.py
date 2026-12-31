
monkey = "door"
box = "window"
banana = "center"
monkey_height = "floor"

print("Initial Position:")
print("Monkey:", monkey)
print("Box:", box)
print("Banana:", banana)

print("\nSteps to get Banana:")

print("1. Monkey moves from door to window.")
monkey = "window"

print("2. Monkey pushes the box to the center.")
box = "center"
monkey = "center"

print("3. Monkey climbs onto the box.")
monkey_height = "on box"

print("4. Monkey grabs the banana.")

print("\nMonkey successfully got the banana!")
