import matplotlib.pyplot as plt
from airfoil_study.xfoil import parse_xfoil_polar

Airfoils = ["E387", "NACA2412", "NACA4412", "SD7037", "S1223", "AG35"]
Re_List = [50000, 100000, 200000, 500000]

for airfoil in Airfoils:
    fig, ax1 = plt.subplots()
    ax2 = ax1.twinx()
    for re in Re_List:
        p = parse_xfoil_polar(f"results/phase4/{airfoil}_Re{re // 1000:03d}k_sweep.txt")
        line, = ax1.plot(p["alpha_deg"], p["cl"], label=f"Re = {re:,}")
        ax2.plot(p["alpha_deg"], p["cd"], "--", color=line.get_color())
    ax1.set_xlabel("alpha (deg)")
    ax1.set_ylabel("CL (solid)")
    ax2.set_ylabel("CD (dashed)")
    ax1.set_title(airfoil)
    ax1.legend()
    fig.savefig(f"figures/phase4/phase4a/{airfoil}_Re_sweep.png", bbox_inches="tight")
