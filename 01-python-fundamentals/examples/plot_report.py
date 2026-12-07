"""Report the yield of one field plot. In VS Code, click the run button (top right)."""

variety = "Sorghum A"
plot_length_m = 5.0
plot_width_m = 3.0
grain_kg = 6.3

area_m2 = plot_length_m * plot_width_m

# One hectare is 10,000 square metres, and one tonne is 1,000 kg.
yield_t_per_ha = (grain_kg / 1000) / (area_m2 / 10_000)

print(f"Variety:  {variety}")
print(f"Area:     {area_m2:.1f} m2")
print(f"Yield:    {yield_t_per_ha:.2f} t/ha")
print(f"Above 4 t/ha? {yield_t_per_ha > 4}")
