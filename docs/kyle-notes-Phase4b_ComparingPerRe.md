**Comparison of how well each airfoil performs relative to each other at different Re from Re = 50,000; 100000; 200000; 500000**

**Constant Conditions**

Viscous Mode

Re = 50000, 100000, 200000, 500000

Iter = 500

Angle of attack: -4° to 16° with step of 0.5°

**Re = 50k**

![Varying Airfoils CL and CD vs alpha when Re = 50k](../figures/phase4/phase4b/Re050k_CL_CD_comparison.png)

[metric_table_Re=50k](../results/phase4/metric_table_Re050k.csv)

At Re = 50k, E387 performs the best within the stated conditions. E387 has the highest max L/D of 38.2. While although S1223 and NACA4412 both have a significantly higher max CL, they also have a higher min CD leading to a lower value for max L/D. Furthermore, S1223 should be treated with caution due its numerous non converged points. SD7037 performs the second best with a max L/D of 34.5. 

**Re = 100k**

![Varying Airfoils CL and CD vs alpha when Re = 100k](../figures/phase4/phase4b/Re100k_CL_CD_comparison.png)

[metric_table_Re=100k](../results/phase4/metric_table_Re100k.csv)

At Re = 100k, E387 still performs the best within the stated conditions with the highest max L/D. However, NACA4412's max L/D changed by a considerable 74% from Re = 50k whereas all the other airfoils' max L/D increased by about 56% - 60%. 

**Re = 200k**

![Varying Airfoils CL and CD vs alpha when Re = 200k](../figures/phase4/phase4b/Re200k_CL_CD_comparison.png)

[metric_table_Re=200k](../results/phase4/metric_table_Re200k.csv)

At Re = 200k, E387 still performs the best within the stated conditions with the highest max L/D. However, NACA4412 is especially fast in catching up. The max L/D for NACA4412 at Re = 200k increased by 41% from its max L/D at Re = 100k (compared to other airfoil's increase of about 34% - 38%) and increased by 146% from its max L/D at Re = 50k (compared to other airfoil's increase ranging from 109% - 121%). This supports the idea that NACA4412 is an especially sensitive to different Re environments.

**Re = 500k**

![Varying Airfoils CL and CD vs alpha when Re = 500k](../figures/phase4/phase4b/Re500k_CL_CD_comparison.png)

[metric_table_Re=500k](../results/phase4/metric_table_Re500k.csv)

Note: [S1223_Re500k_upward_sweep_(-3.5°;-2°).txt](../results/phase4/S1223_Re500k_upward_sweep_(-3.5°;-2°).txt)  [S1223_Re500k_downward_sweep_(-3.5°;-2°).txt](../results/phase4/S1223_Re500k_downward_sweep_(-3.5°;-2°).txt)

From −3° and −2.5°, CL jumps from 0.4096 to 0.8258 while CD drops from 0.03261 to 0.00848. Due to the large increase and decrease in CL and CD, upwards and downwards polar sweeps were simulated between -3.5° and -2° with increments of 0.05° to investigate further. 

Upwards sweep to -3° led to CL = 0.7240 and CD = 0.01952. Downwards sweep to -3° led to CL = 0.7347 and CD = 0.01890. Upwards sweep and downwards sweep values of CL and CD differ although not substantially. The original CL and CD at -3° are 0.4096 and 0.03261 respectively which do differ substantially from the values of CL and CD obtained from the upwards/downwards sweep.

Downwards and upwards sweep to -2.5° both led to CL = 0.8447 and CD = 0.01599. The original CL and CD at -2.5° are 0.8258 and 0.00848. The CL does not differ substantially from the CL obtained from the upwards and downwards sweep although the CD does differ substantially.

It appears that XFOIL converged onto a different solution branch at around -2.5°.

At Re = 500k, S1223 has a sudden boost and takes over with the highest max L/D of 182.86. At Re = 50k, 100k, 200k, S1223 has consistently achieved a max L/D similar to other airfoils so S1223's huge jump to being first in efficiency is extremely surprising. It is clear that S1223 performs better at higher Re numbers, potentially from Re > 500k. From Re = 50k to Re = 500k, S1223's max L/D increases by 540% compared to other airfoil's increase in max L/D ranging from 280% - 300%.

**Difficulties working with low Re**: It is also clear through these graphs the difficulties of working with low Re. The graphs of Re = 50k has numerous jagged and abrupt changes such as at 0°/4° for S1223 and at 10° for NACA4412. However as Re increases, the amount of jags and abrupt changes decreases and the curves grow smoother and smoother as seen in Re = 500k. At Re = 50k AG35, E387, NACA4412, NACA2412, SD7037, S1223 all have at least one non converged points but as Re increases, the amount of non converged points decreases and decreases. At Re = 500k, only E387 contains non converged points at -4° and 14.5°.

**Further Notes**: These rankings are all comparisons based on sampled 2-D XFOIL under the conditions listed above.
