"""Simulate a seedling's growth. In VS Code, click the run button (top right)."""

height_cm = 5.0
target_cm = 20.0
day = 0

while height_cm < target_cm:
    day += 1
    if day % 7 == 0:
        growth_cm = 0.5  # every seventh day is cool, so growth is slow
    else:
        growth_cm = 1.5
    height_cm += growth_cm
    print(f"Day {day:>2}: {height_cm:>5.1f} cm {'#' * int(height_cm)}")

print(f"Reached {target_cm} cm on day {day}.")
