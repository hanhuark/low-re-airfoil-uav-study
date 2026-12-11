**Comparison of how well each airfoil performs relative to each other at different Re from Re = 50,000; 100000; 200000; 500000**

**Constant Conditions**

Viscous Mode

Re = 50000, 100000, 200000, 500000

Iter = 500

Angle of attack: -4° to 16° with step of 0.5°

**Re = 50k**

![Varying Airfoils CL and CD vs alpha when Re = 50k](../figures/phase4/phase4b/Re050k_CL_CD_comparison.png)

[metric_table_Re=50k](../results/phase4/metric_table_Re050k.csv)

At Re = 50k, E387 performs the best overall. E387 has the highest max L/D of 38.2. While although S1223 and NACA4412 both have a significantly higher max CL, they also have a higher min CD leading to a lower value for max L/D. Furthermore, S1223 should be treated with caution due its numerous non converged points. SD7037 performs the second best with a max L/D of 34.5. 

**Re = 100k**

![Varying Airfoils CL and CD vs alpha when Re = 100k](../figures/phase4/phase4b/Re100k_CL_CD_comparison.png)

[metric_table_Re=100k](../results/phase4/metric_table_Re100k.csv)

At Re = 100k, E387 still performs the best overall with the highest max L/D. However, NACA4412's max L/D changed by a considerable 74% from Re = 50k whereas all the other airfoils' max L/D increased by about 56% - 60%. 

**Re = 200k**

![Varying Airfoils CL and CD vs alpha when Re = 200k](../figures/phase4/phase4b/Re200k_CL_CD_comparison.png)

[metric_table_Re=200k](../results/phase4/metric_table_Re200k.csv)

At Re = 200k, E387 still performs the best overall with the highest max L/D. However, NACA4412 is especially fast in catching up. The max L/D for NACA4412 at Re = 200k increased by 41% from its max L/D at Re = 100k (compared to other airfoil's increase of about 34% - 38%) and increased by 146% from its max L/D at Re = 50k (compared to other airfoil's increase of about 109% - 121%). This supports the idea that NACA4412 is an especially sensitive to different Re environments.

**Re = 500k**

![Varying Airfoils CL and CD vs alpha when Re = 500k](../figures/phase4/phase4b/Re500k_CL_CD_comparison.png)

[metric_table_Re=500k](../results/phase4/metric_table_Re500k.csv)

At Re = 500k, S1223 has a sudden boost and takes over with the highest max L/D of 182.86. There is high confidence in the data for S1223 at Re = 500k because all the data points converge. At Re = 50k, 100k, 200k, S1223 has consistently achieved a max L/D similar to other airfoils so S1223's huge jump to being first in efficiency is extremely surprising. It is clear that S1223 performs better at higher Re numbers, potentially from Re > 500k. From Re = 50k to Re = 500k, S1223's max L/D increases by 540% compared to other airfoil's increase in max L/D of about 280% - 300%.

**Difficulties working with low Re**: It is also clear through these graphs the difficulties of working with low Re. The graphs of Re = 50k has numerous jagged and abrupt changes but as Re increases, the amount of jags and abrupt changes decreases and the curves grow smoother and smoother as seen in Re = 500k. At Re = 50k there are numerous non converged points for multiple airfoils but as Re increases, the amount of non converged points decreases and decreases.
