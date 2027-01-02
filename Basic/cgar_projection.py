start_tb = 5.0
end_tb = 120
years = 4

cagr = (end_tb / start_tb) ** (1.0 / years) - 1.0
print(f"5-Year Data CAGR: {cagr:.1%}")
year_6 = start_tb * ((1 + cagr) ** 6)

print(f"Year 6 Projection: {year_6:.2f} TB")