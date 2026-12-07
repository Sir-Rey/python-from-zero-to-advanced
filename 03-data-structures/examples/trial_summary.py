"""Summarise a small simulated sorghum trial. In VS Code, click the run button (top right)."""

plots = [
    {"variety": "A", "block": 1, "yield_t_ha": 4.2},
    {"variety": "B", "block": 1, "yield_t_ha": 3.6},
    {"variety": "C", "block": 1, "yield_t_ha": 5.0},
    {"variety": "A", "block": 2, "yield_t_ha": 4.6},
    {"variety": "B", "block": 2, "yield_t_ha": 3.9},
    {"variety": "C", "block": 2, "yield_t_ha": 4.7},
]

# Collect the yields of each variety in its own list.
yields_by_variety = {}
for plot in plots:
    variety = plot["variety"]
    if variety not in yields_by_variety:
        yields_by_variety[variety] = []
    yields_by_variety[variety].append(plot["yield_t_ha"])

print(f"{'Variety':<10}{'Plots':>6}{'Mean':>7}")
for variety, yields in yields_by_variety.items():
    mean = sum(yields) / len(yields)
    print(f"{variety:<10}{len(yields):>6}{mean:>7.2f}")
