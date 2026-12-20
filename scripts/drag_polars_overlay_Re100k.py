import matplotlib.pyplot as plt
from airfoil_study.xfoil import parse_xfoil_polar

for airfoil in ["E387", "NACA2412", "NACA4412", "SD7037", "S1223", "AG35"]:
    p = parse_xfoil_polar(f"results/phase4/{airfoil}_Re100k_sweep.txt")
    plt.plot(p["cd"], p["cl"], label=airfoil)

plt.xlabel("cd")
plt.ylabel("cl")
plt.title("Drag polars at Re = 100,000")
plt.legend()
plt.savefig("figures/drag_polars_overlay_Re100k.png")
