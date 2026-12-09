import os
import matplotlib.pyplot as plt
from airfoil_study.xfoil import parse_xfoil_polar

os.makedirs("figures/phase4", exist_ok=True)

Airfoils = ["E387", "NACA2412", "NACA4412", "SD7037", "S1223", "AG35"]

for re in [50000, 100000, 200000, 500000]:
    fig, ax1 = plt.subplots(figsize=(9, 5))
    ax2 = ax1.twinx()
    for airfoil in Airfoils:
        p = parse_xfoil_polar(f"results/phase4/{airfoil}_Re{re // 1000:03d}k_sweep.txt")
        line, = ax1.plot(p["alpha_deg"], p["cl"], label=airfoil)
        ax2.plot(p["alpha_deg"], p["cd"], "--", color=line.get_color())
    ax1.set_xlabel("alpha (deg)")
    ax1.set_ylabel("CL (solid)")
    ax2.set_ylabel("CD (dashed)")
    ax1.set_title(f"Re = {re:,}")
    ax1.legend()
    fig.savefig(f"figures/phase4/Re{re // 1000:03d}k_CL_CD_comparison.png", bbox_inches="tight")
    plt.close(fig)
    
