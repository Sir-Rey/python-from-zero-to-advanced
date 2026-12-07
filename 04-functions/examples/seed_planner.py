"""Plan the seed needed for each plot. In VS Code, click the run button (top right)."""


def seeds_needed(area_m2, plants_per_m2, germination=0.9):
    """Return the number of seeds to sow, allowing for some that won't germinate."""
    return round(area_m2 * plants_per_m2 / germination)


def print_plan(areas_m2, plants_per_m2):
    """Print the seeds needed for each plot, and the total."""
    total = 0
    for name, area_m2 in areas_m2.items():
        seeds = seeds_needed(area_m2, plants_per_m2)
        total += seeds
        print(f"{name:<8}{seeds:>6} seeds")
    print(f"{'Total':<8}{total:>6} seeds")


print_plan({"North": 15, "South": 20, "East": 12}, plants_per_m2=10)
