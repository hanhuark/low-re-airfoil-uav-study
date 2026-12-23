**Introduction** 

Small UAVs have become more and more prominent through their versatile applications ranging from surveying and research to agricultural monitoring. For these applications, majority of the UAVs have relatively small wings 
and low airspeed. As a result these UAVs will operate in low Reynolds number regimes where viscous forces dominate. Large conventional airfoils used in commercial airliners will not be viable due to different operating 
Reynolds number. While low Reynolds number regimes usually produce laminar flow, the boundary layers are more prone to separation under the pressure gradient, leading to frequent laminar separation bubbles which will be seen in this study. XFOIL will be used in order to simulate each of the airfoils at specific Reynolds number but the unpredictability of low Reynolds number airflow due to increased flow sensitivity will lead to numerous angles that do not converge. 

This study compares six airfoils: four airfoils developed for low Reynolds number regimes (AG35, E387, SD7037, S1223) and two conventional reference airfoils (NACA2412, NACA4412), using XFOIL 6.99 at Reynolds numbers of 50,000, 100,000, 200,000, and 500,000 to 1) examine how lift, drag, stall behavior, and efficiency trade off, 2) highlight potential applications of each airfoil, 3) document where the solver failed to converge and 4) determine the best performing airfoil at each Reynolds number by maximum lift to drag ratio. The XFOIL simulations used PANE, viscous mode, iter = 500, and alpha = -4° to 16° with step of 0.5°.

**Background** 

In aerodynamics, the coefficient of lift (cl) is a number used to quantify how effective an airfoil is at producing lift. A higher cl represents more lift force that is being generated and vice versa. cl is dependent on 
the lift force, air density, velocity, and the shape of the wing. The coefficient of drag (cd) is a number used to quantify how much drag an airfoil is capable of producing. cd is also dependent on the drag force, air 
density, velocity, and the shape of the airfoil. Reynolds number (Re) represents the ratio of inertial forces to viscous forces. Low Re represents relatively higher viscous forces and vice versa. The angle of attack 
(alpha) is defined as the angle between the chord line and the direction of airflow. Angle of attack helps generate lift but also eventually starts creating more drag than lift at a certain angle of attack. This specific 
angle of attack is known as the stall angleand it depends on the airfoil, Re, and flow conditions. The lift to drag ratio (cl/cd) represents the ratio of lift to drag. cl/cd is an especially helpful aerodynamic 
metric in order to determine the efficiency ofan airfoil. A cl/cd > 1 indicates that there is a higher lift force compared to drag force and vice versa. The higher the cl/cd, the more efficient an airfoil is.

**Methods** 

In this study, we examined AG35 (max thickness = 8.7%), E387 (max thickness = 9.1%), NACA2412 (max thickness = 12%), NACA4412 (max thickness = 12%), SD7037 (max thickness = 9.2%), and S1223 (max thickness = 12.1%). 

XFOIL 6.99 was operated under the following conditions: PANE, viscous mode, iter = 500, alpha = -4° to 16° with step of 0.5° and varying Re from Re = 50,000; 100,000; 200,000; and 500,000. The raw XFOIL data was used to 
create lift curves, airfoil comparison plots at fixed Re, Re comparison plots at each airfoil, and metric tables at each Re. The script used to create lift curves for each airfoil at Re = 100,000 can be found at 
[phase3_poststall_behavior.py](../scripts/phase3_poststall_behavior.py). The script used to create figures comparing airfoil performance across Re for each airfoil can be found at [phase4a_ReSweep_IndividualAirfoil.py]
(../scripts/phase4a_ReSweep_IndividualAirfoil.py). The script used to create figures comparing airfoil performance across airfoils at each Re can be found at [phase4b_AirfoilSweep_IndividualRe.py]
(../scripts/phase4b_AirfoilSweep_IndividualRe.py). A metric table with aerodynamic metrics (cl max, alpha at cl max, cd min,	alpha at cd min, max cl/cd, and	 alpha at max cl/cd for each Re was also created using the 
script that can be found at [phase4b_metric_table.py](../scripts/phase4b_metric_table.py). In this study, the stall angle is determined through alpha at cl max in addition to visual analysis of the lift curves. However,
the stall angles used are not experimentally established stall angles. Lift curves for each airfoil at Re = 100,000 were first generated before being expanded to different Re and plotted onto airfoil comparison plots at 
fixed Re.

Angles that did not converge were reattempted using two methods: 1) upwards sweep, 2) downwards sweep. When completing the upwards sweep, alpha was increased in increments of 0.1° starting from a previous converged angle 
until alpha reached the non-converged angle. Once alpha reached the non-converged angle, the new convergence status was recorded whether or not XFOIL managed to converge onto a solution. The downwards sweep was completed 
in a similar fashion. Alpha was decreased in increments of 0.1° starting from a succeeding converged angle until alpha reached the non-converged angle. Once alpha reached the non-converged angle, the new convergence 
status was recorded whether or not XFOIL managed to converge onto a solution. The new convergence status from both the upwards sweep and downwards sweep were both recorded for any non-converged angle. Non-converged angles 
were not added to the raw XFOIL data even if XFOIL managed to converge after upwards/downwards sweep. 

The comparisons made between the airfoils are a result of sampled 2-D XFOIL results under the conditions listed and cannot be generalized for a general ranking of airfoil performance for a UAV.

**Results** (Lift curves, drag polars, cl/cd comparison, and metric table)

This section presents the XFOIL results for AG35, E387, NACA2412, NACA4412, SD7037, and S1223 at Re = 50,000; 100,000; 200,000; and 500,000. All values are sampled 2-D XFOIL results under the conditions stated in the 
methods section. 

*Raw XFOIL data*

[AG35 (Re = 050000)](../results/phase4/AG35_Re050k_sweep.txt) Table 1.0

[AG35 (Re = 100000)](../results/phase4/AG35_Re100k_sweep.txt) Table 1.1

[AG35 (Re = 200000)](../results/phase4/AG35_Re200k_sweep.txt) Table 1.2

[AG35 (Re = 500000)](../results/phase4/AG35_Re500k_sweep.txt) Table 1.3

[E387_(Re = 050000)](../results/phase4/E387_Re050k_sweep.txt) Table 2.0

[E387_(Re = 100000)](../results/phase4/E387_Re100k_sweep.txt) Table 2.1

[E387_(Re = 200000)](../results/phase4/E387_Re200k_sweep.txt) Table 2.2

[E387_(Re = 500000)](../results/phase4/E387_Re500k_sweep.txt) Table 2.3

[NACA2412_(Re = 050000)](../results/phase4/NACA2412_Re050k_sweep.txt) Table 3.0

[NACA2412_(Re = 100000)](../results/phase4/NACA2412_Re100k_sweep.txt) Table 3.1

[NACA2412_(Re = 200000)](../results/phase4/NACA2412_Re200k_sweep.txt) Table 3.2

[NACA2412_(Re = 500000)](../results/phase4/NACA2412_Re500k_sweep.txt) Table 3.3

[NACA4412_(Re = 050000)](../results/phase4/NACA4412_Re050k_sweep.txt) Table 4.0

[NACA4412_(Re = 100000)](../results/phase4/NACA4412_Re100k_sweep.txt) Table 4.1

[NACA4412_(Re = 200000)](../results/phase4/NACA4412_Re200k_sweep.txt) Table 4.2

[NACA4412_(Re = 500000)](../results/phase4/NACA4412_Re500k_sweep.txt) Table 4.3

[SD7037_(Re = 050000)](../results/phase4/SD7037_Re050k_sweep.txt) Table 5.0

[SD7037_(Re = 100000)](../results/phase4/SD7037_Re100k_sweep.txt) Table 5.1

[SD7037_(Re = 200000)](../results/phase4/SD7037_Re200k_sweep.txt) Table 5.2

[SD7037_(Re = 500000)](../results/phase4/SD7037_Re500k_sweep.txt) Table 5.3

[S1223_(Re = 050000)](../results/phase4/S1223_Re050k_sweep.txt) Table 6.0

[S1223_(Re = 100000)](../results/phase4/S1223_Re100k_sweep.txt) Table 6.1

[S1223_(Re = 200000)](../results/phase4/S1223_Re200k_sweep.txt) Table 6.2

[S1223_(Re = 500000)](../results/phase4/S1223_Re500k_sweep.txt) Table 6.3

[S1223_Re050k_upward_sweep_(-1°;0.5°).txt](../results/phase4/S1223_Re050k_upward_sweep_(-1°;0.5°).txt) Table 6.4

[S1223_Re100k_upward_sweep_(-2°;-0.5°).txt](../results/phase4/S1223_Re100k_upward_sweep_(-2°;-0.5°).txt) Table 6.5

[S1223_Re100k_downward_sweep_(-2°;-0.5°).txt](../results/phase4/S1223_Re100k_downward_sweep_(-2°;-0.5°).txt) Table 6.6

[S1223_Re200k_upward_sweep_(-3°;-1.5°).txt](../results/phase4/S1223_Re200k_upward_sweep_(-3°;-1.5°).txt) Table 6.7

[S1223_Re200k_downward_sweep_(-3°;-1.5°).txt](../results/phase4/S1223_Re200k_downward_sweep_(-3°;-1.5°).txt) Table 6.8

[S1223_Re500k_upward_sweep_(-3.5°;-2°).txt](../results/phase4/S1223_Re500k_upward_sweep_(-3.5°;-2°).txt) Table 6.9

[S1223_Re500k_downward_sweep_(-3.5°;-2°).txt](../results/phase4/S1223_Re500k_downward_sweep_(-3.5°;-2°).txt) Table 6.10

**-----------------------------------------------------------------------------------------------------------------------------------------**


*cl and cd vs alpha for AG35, E387, NACA2412, NACA4412, SD7037, and S1223 at Re = 100,000 (Figures 1.0-1.5)*

![NACA2412 post-stall behavior at Re = 100,000](../figures/NACA2412_Re100k_poststall.png) 
Figure 1.0

The stall angle for NACA2412 is estimated to be at 12° (Figure 1.0). After stalling, cl gradually eases downwards from 12°-13.5° before dropping abruptly. 

**-----------------------------------------------------------------------------------------------------------------------------------------**

![NACA4412 post-stall behavior at Re = 100,000](../figures/NACA4412_Re100k_poststall.png)  
Figure 1.1

The stall angle for NACA4412 is estimated to be at 15° (Figure 1.1). Figure 1.1 displays an interesting behavior where the figure appears to have a "double hump." The first time cl drops is around 
9.5° but cl starts increasing again at 12° until it drops again at 15°. There appears to be a laminar separation bubble that causes the dip in lift, but the bubble doesn't grow too long and reattachs to the airfoil 
causing cl to start increasing again until 15° where stall occurs. This can be reinforced by looking at the Top_Xtr values at 9.5°, 10°, and 10.5° where Top_Xtr = 0.3507, 0.2909, and 0.2239 respectively. The rate at which 
Top_Xtr changes preceding and following the 9.5°-10.5° interval is around -0.4/+0.5° and -0.1/+0.5° respectively compared to an abrupt around -0.65/+0.5° in the 9.5°-10.5° interval (Table 4.1). This higher rate of change 
of Top_Xtr in this interval can potentially signify that the separation point has become further upstream than the natural transition point and most likely resulted in a laminar separation bubble. However, this is only a 
possibility and not for certain.

**-----------------------------------------------------------------------------------------------------------------------------------------**
![E387 post-stall behavior at Re = 100,000](../figures/E387_Re100k_poststall.png)
Figure 1.2

The stall angle for E387 is estimated to be at 11° (Figure 1.2). Figure 1.2 also displays a behavior similar to NACA4412 where the graph appears to have a "double hump." The first instance in which cl drops is around 8°. 
However, cl starts increasing again at 9.5° until it drops at 11°. Similarly to NACA4412, there appears to be a laminar separation bubble but the rate of change of Top_Xtr is more extreme for this airfoil. 
The rate of change of Top_Xtr during the interval where cl first drops (8°-8.5°) is around -1.7/+0.5° compared to -0.2/+0.5° preceding this interval and -0.1/+0.5° following this interval (Table 2.1). It is likely that 
the laminar separation bubble also reattached via turbulent airflow because cl continues increasing until 11°. After 11°, cl decreases gradually and from 13.5°-14°, cl drops by 25% (Table 2.1).

**-----------------------------------------------------------------------------------------------------------------------------------------**
![SD7037 post-stall behavior at Re = 100,000](../figures/SD7037_Re100k_poststall.png)
Figure 1.3

The stall angle for SD7037 is estimated to be at 12° (Figure 1.3). After 12°, cl drops at an increasingly rapid rate with the exception being 15.5°-16° where cl drops significantly. The cd continues to increase.

**-----------------------------------------------------------------------------------------------------------------------------------------**
![S1223 post-stall behavior at Re = 100,000](../figures/S1223_Re100k_poststall.png)
Figure 1.4

The stall angle for S1223 is estimated to be 11.5° although that estimate is made with low confidence (Figure 1.4). The graph of cl and cd vs alpha exhibits lots of abnormalities. cl increases linearly from -1° to 10° but 
at from 10° to 11.5°, there is a sharp drop in cl before increasing again, possibly due to a laminar separation bubble reattaching. From 11.5° to 13.5°, cl continue to drop sharply while cd increases sharply. However 
following 13.5°, cl still continues to rise which is strange and could be attributed to XFOIL creating a different solution branch. This figure is not reliable due to numerous non-converged angles at 12°, 12.5°, and
14.5° (Table 6.1). The non-converged angle at 14.5° specifically could have been the cause for a separate solution branch after 14.5° leading cl to increase after 14.5° even though it should theoretically decrease.

**-----------------------------------------------------------------------------------------------------------------------------------------**
![AG35 post-stall behavior at Re = 100,000](../figures/AG35_Re100k_poststall.png)
Figure 1.5

The stall angle for AG35 is estimated to be at 11° (Figure 1.5). From 1° to 11°, cl increases almost perfectly at a linear rate and starts dropping after 11° due to stall. The cd appears to be 
exhibiting an exponential behavior where cd barely increases from -2° to 2.5° and starts to increase more and more rapidly after 2.5°. 

**-----------------------------------------------------------------------------------------------------------------------------------------**

*Next, Re comparison plots at each airfoil (Figures 2.0-2.5)*

![AG35 cl and cd vs alpha across Reynolds number](../figures/phase4/phase4a/AG35_Re_sweep.png)
Figure 2.0

**-----------------------------------------------------------------------------------------------------------------------------------------**

![E387 cl and cd vs alpha across Reynolds number](../figures/phase4/phase4a/E387_Re_sweep.png)
Figure 2.1

**-----------------------------------------------------------------------------------------------------------------------------------------**

![NACA2412 cl and cd vs alpha across Reynolds number](../figures/phase4/phase4a/NACA2412_Re_sweep.png)
Figure 2.2

**-----------------------------------------------------------------------------------------------------------------------------------------**

![NACA4412 cl and cd vs alpha across Reynolds number](../figures/phase4/phase4a/NACA4412_Re_sweep.png)
Figure 2.3

**-----------------------------------------------------------------------------------------------------------------------------------------**

![S1223 cl and cd vs alpha across Reynolds number](../figures/phase4/phase4a/S1223_Re_sweep.png)
Figure 2.4

**-----------------------------------------------------------------------------------------------------------------------------------------**

![SD7037 cl and cd vs alpha across Reynolds number](../figures/phase4/phase4a/SD7037_Re_sweep.png)
Figure 2.5

**-----------------------------------------------------------------------------------------------------------------------------------------**

*Airfoil comparison plots at fixed Re (Figure 3.0-3.3)* 

![Varying Airfoils cl and cd vs alpha when Re = 50k](../figures/phase4/phase4b/Re050k_CL_CD_comparison.png)
Figure 3.0

From −0.5° to 0°, cl of S1223 increased from 0.6358 to 1.0931 while cd decreased from 0.5061 to 0.03351 (Table 6.0). Due to the large increase in cl, an upward polar sweep was simulated between -1° to 0.5° with increments of 0.05° to investigate further. A downwards polar sweep could not be simulated from -1° to 0.5° with increments of 0.05° due to four non-converged angles occurring in a row.

Upwards sweep to -0.5° led to cl = 0.9804 and cd = 0.03461 (Table 6.4). The original cl and cd at -0.5° from the calculated polar for S1223 at Re  = 50,000 were 0.6358 and 0.05061 respectively which differ substantially from the value of cl obtained from the upwards sweep (Table 6.0).

Upwards sweep to 0° led to the same cl and cd at 0° from the calculated polar for S1223 at Re  = 50,000 with cl = 1.0931 and cd =  0.03351 (Table 6.0, Table 6.4).
From -1° to -0.5°, XFOIL seems to have converged onto a different solution branch but converged back to the upwards sweeping solution branch starting at 0° (Figure 3.0).

**-----------------------------------------------------------------------------------------------------------------------------------------**

![Varying Airfoils cl and cd vs alpha when Re = 100k](../figures/phase4/phase4b/Re100k_CL_CD_comparison.png)
Figure 3.1

From −1.5° to -1°, cl of S1223 increased from 0.6331 to 1.0530 while cd decreased from 0.04298 to 0.02260 (Table 6.1). Due to the large increase in cl, an upward and downward polar sweep was simulated between -2° to -0.5° with increments of 0.05° to investigate further. 

Upwards sweep to -1.5° led to cl = 0.6331 and cd =  0.04298 (Table 6.5). Downwards sweep to -1.5° led to cl = 0.9584 and cd =  0.02370 (Table 6.6). The original cl and cd at -1.5° from the calculated polar for S1223 at Re = 100,000 were 0.6331 and  0.04298 respectively which is the exact same as the values of cl and cd obtained from the upwards sweep but differs substantially from the value of cl obtained from the downwards sweep.

Upwards/downwards sweep to -1° led to the same cl and cd at -1° from the calculated polar for S1223 at Re  = 100,000 with cl = 1.0530 and cd =  0.02260 (Table 6.1, Table 6.5, Table 6.6).
For angles less than -1.5°, XFOIL could be using the upwards sweeping solution branch and for angles greater than -1°, XFOIL begins using the downwards sweeping solution branch helping explain the increase in cl from -1.5° to -1° (Figure 3.1).

**-----------------------------------------------------------------------------------------------------------------------------------------**

![Varying Airfoils cl and cd vs alpha when Re = 200k](../figures/phase4/phase4b/Re200k_CL_CD_comparison.png)
Figure 3.2

From −2.5° to -2°, cl of S1223 increased from 0.4846 to 0.8942 while cd decreased from 0.04498 to 0.02083 (Table 6.2). Due to the large increase in cl, an upward and downward polar sweep was simulated between -3° to -1.5° with increments of 0.05° to investigate further. 

Upwards sweep to -2.5° led to cl = 0.4846 and cd = 0.04498 (Table 6.7). Downwards sweep to -2.5° led to cl = 0.5026 and cd = 0.03259 (Table 6.8). The original cl and cd at -2.5° from the calculated polar for S1223 at Re  = 200,000 were 0.4846 and 0.04498 respectively which is the exact same as the values of cl and cd obtained from the upwards sweep and does not differ substantially from the value of cl obtained from the downwards sweep.

Upwards sweep to -2° led to cl = 0.6264 and cd = 0.03666 (Table 6.7). Downwards sweep to -2° led to cl = 0.8942 and cd = 0.02083 (Table 6.8). The original cl and cd at -2° from the calculated polar for S1223 at Re  = 200,000 were 0.8942 and 0.02083 respectively which is the exact same as the values of cl and cd obtained from the downwards sweep but differs substantially from the value of cl obtained from the upwards sweep.
Similarly, XFOIL seems to first converge onto the upwards sweeping branch for angles up until -2.5° and converges onto the downwards sweeping branch for angles greater than -2.5° (Figure 3.2).

**-----------------------------------------------------------------------------------------------------------------------------------------**

![Varying Airfoils cl and cd vs alpha when Re = 500k](../figures/phase4/phase4b/Re500k_CL_CD_comparison.png)
Figure 3.3

From −3° to −2.5°, cl of S1223 increased from 0.4096 to 0.8258 while cd decreased from 0.03261 to 0.00848 (Table 6.3). Due to the large increase and decrease in cl and cd, upwards and downwards polar sweeps were simulated between -3.5° to -2° with increments of 0.05° to investigate further.

Upwards sweep to -3° led to cl = 0.7240 and cd = 0.01952 (Table 6.9). Downwards sweep to -3° led to cl = 0.7347 and cd = 0.01890 (Table 6.10). Upwards sweep and downwards sweep values of cl and cd differ although not substantially. The original cl and cd at -3° from the calculated polar for S1223 at Re = 500,000 were 0.4096 and 0.03261 respectively which do differ substantially from the value of cl obtained from the upwards/downwards sweep.

Downwards and upwards sweep to -2.5° both led to cl = 0.8447 and cd = 0.01599 (Table 6.9, Table 6.10). The original cl and cd from the calculated polar for S1223 at Re = 500,000 at -2.5° were 0.8258 and 0.00848 respectively which do not differ substantially from the cl obtained from the upwards/downwards sweep. 

It appears that XFOIL converged onto a different solution branch separate from the upwards and downwards sweeping solution branch at angles less than -2.5° and then converged onto the upwards and downwards sweeping soluton for angles greater than -2.5° (Figure 3.3).

Overall, at Re = 50,000, 100,000, 200,000, and 500,000, XFOIL seems to be continuously switching between the upwards sweeping solution branch and the downwards sweeping branch for S1223 causing sudden changes.

**-----------------------------------------------------------------------------------------------------------------------------------------**

*Drag polar comparison at Re = 100,000*

![Drag polar comparison at Re = 100,000](../figures/drag_polars_overlay_Re100k.png)

Figure 3.4

**-----------------------------------------------------------------------------------------------------------------------------------------**

*Metric tables were generated (Tables 7.0-7.3)*

<img width="856" height="248" alt="metric_table_Re=50k" src="https://github.com/user-attachments/assets/38279463-df19-4f9b-bda0-de589874037f" />

Table 7.0 (Re = 50,000)

**-----------------------------------------------------------------------------------------------------------------------------------------**
<img width="821" height="249" alt="metric_table_Re=100k" src="https://github.com/user-attachments/assets/0337d933-01d3-49be-88fc-e90a66f73691" />

Table 7.1 (Re = 100,000)

**-----------------------------------------------------------------------------------------------------------------------------------------**
<img width="820" height="248" alt="metric_table_Re=200k" src="https://github.com/user-attachments/assets/da1ed664-9a01-49d6-b030-bcd5d09c2b32" />

Table 7.2 (Re = 200,000)

**-----------------------------------------------------------------------------------------------------------------------------------------**
<img width="821" height="247" alt="metric_table_Re=500k" src="https://github.com/user-attachments/assets/908841a4-08e0-4628-9beb-832d460670db" />

Table 7.3 (Re = 500,000)

**-----------------------------------------------------------------------------------------------------------------------------------------**

This section describes how each airfoil’s max cl/cd changes as Re increases.

At Re = 50,000, E387 had the highest max cl/cd of 38.2 (Table 7.0). SD7037 had the second highest max cl/cd of 34.5 (Table 7.0). From Re = 50,000 to Re = 200,000, NACA4412’s max cl/cd started increasing at a larger 
percentage relative to AG35, E387, NACA2412, SD7037, and S1223. NACA4412’s max cl/cd was around 31.8 at Re = 50,000 (Table 7.0). From Re = 50,000 to Re = 100,000, its max cl/cd increased by 74% compared to the other five 
airfoils’ (AG35, E387, NACA2412, SD7037, S1223) increase ranging from around 56% to 60% (Table 7.1). From Re = 100,000 to Re = 200,000, its max cl/cd increased by 41% compared to the other five airfoils’ (AG35, E387, 
NACA2412, SD7037, S1223) increase ranging from around 34% to 38% (Table 7.2). This resulted in a total increase in max cl/cd of 146% for NACA4412 from Re = 50,000 to Re = 200,000 compared to the other five airfoils’ 
(AG35, E387, NACA2412, SD7037, S1223) increase ranging from around 109% to 121% (Tables 7.0-7.2). From Re = 200,000 to Re = 500,000, excluding S1223, NACA4412 still remained as the airfoil whose max cl/cd increased the 
most (increase of about 39%) compared to the other four airfoils’ (AG35, E387, NACA2412, SD7037) increase ranging from around 33% to 37% (Table 7.3).

S1223 was excluded from the Re = 200,000 to Re = 500,000 comparison because at Re = 500,000, S1223 abruptly took the lead with the highest max cl/cd of 182.86 (Table 7.3) from E387 which previously held the highest max 
cl/cd at Re = 50,000, 100,000, and 200,000 (Tables 7.0-7.3). S1223’s max cl/cd increased by 159% from Re = 200,000 to Re = 500,000, an outlier relative to the other five airfoils’ (AG35, E387, NACA2412, NACA4412, SD7037) 
increase ranging from around 33% to 39% (Tables 7.2-7.3). At Re = 50,000, 100,000, and 200,000, S1223 consistently achieved a max cl/cd in the middle range and change in max cl/cd near the low end compared to the other 
four airfoils (AG35, NACA2412, NACA4412, SD7037), so S1223's increase to first place in efficiency was unexpected (Tables 7.0-7.3). Due to S1223’s sudden increase in max cl/cd at Re = 500,000, from Re = 50,000 to Re = 
500,000, S1223 had the greatest change in max cl/cd (increase of 440%) compared to the other five airfoils’ (AG35, E387, NACA2412, NACA4412, SD7037) increase of about 180% to 240% (Tables 7.0-7.3). Values at Re = 50,000 
and values for S1223 should be treated with caution due to numerous non-converged angles and irregular curves (Figure 3.0). The sudden increase in max cl/cd for S1223 could be potentially caused by a different solution 
branch being converged onto at around -2.5° as noted under Figure 3.3. 

SD7037 maintained a mostly consistent ranking of second to fourth having a max cl/cd within about 14% of E387’s max cl/cd at every Re (Tables 7.0-7.3). AG35 also maintained a mostly consistent ranking of fifth or sixth in 
max cl/cd despite having the lowest cd min at all Re (Tables 7.0-7.3). However, it is worth noting that at Re = 500,000, AG35 and SD7037 had essentially the same cd min (difference of 0.00008) (Table 7.3). From Re = 
50,000 to Re = 500,000, NACA2412 had the lowest increase in max cl/cd of about 177% (Tables 7.0-7.3). NACA2412 also consistently interchangeably ranked fifth and sixth with AG35 in max cl/cd at Re = 100,000, 200,000, and 
500,000 (Tables 7.1-7.3). At Re = 50,000, NACA4412 had the lowest max cl/cd although this was essentially the same as AG35’s max cl/cd (difference of 0.03) (Table 7.0).

*Non-converged angles*

- *AG35 at Re = 50000* 
  - 12° converges only from below ( CL = 0.8969; Cm = -0.0491; CD = 0.13161; CDp = 0.12458; Top Xtr= 0.1595; Bot Xtr = 1.0000 )
- *E387 at Re = 50,000*
  - 10° converges only from below ( CL = 1.2334; Cm = -0.0403; CD = 0.04924; CDp = 0.03916; Top Xtr = 0.0902; Bot Xtr = 1.0000 )
  - 14° converges from above ( CL = 0.9488; Cm = -0.0878; CD = 0.18004; CDp = 0.17332; Top Xtr = 0.2224; Bot Xtr = 1.0000 )
  - 14° converges from below ( CL = 0.8260; Cm = -0.0649; CD = 0.15928; CDp = 0.15327; Top Xtr = 0.1268; Bot Xtr = 1.0000 )
- *E387 at Re = 500,000*
  - -4° converges from below ( CL = -0.0471; Cm = -0.0839; CD = 0.02031; CDp = 0.01524; Top Xtr = 0.7545; Bot Xtr = 0.0392 )
  - -4° converges from above ( CL = -0.0482; Cm = -0.0793; CD = 0.00670; CDp = 0.00096; Top Xtr = 0.7458; Bot Xtr = 0.0185 )
  - 14.5° converges only from below ( CL = 1.1476; Cm = -0.0369; CD = 0.09205; CDp = 0.08907; Top Xtr = 0.0131; Bot Xtr = 1.0000 )
- *NACA2412 at Re = 5,0000*
  - 12.5° converges only from above ( CL = 0.7415; Cm = -0.0551; CD = 0.15169; CDp = 0.14376; Top Xtr = 0.3131; Bot Xtr = 1.000 )
- *NACA2412 at Re = 100,000*
  - 15° converges only from above ( CL = 0.6439; Cm = -0.0327; CD = 0.16793; CDp = 0.16280; Top_Xtr = 0.1526; Bot_Xtr = 1.0000 )
- *NACA2412 at Re = 200,0000*
  - -2.5° converges from above/below ( CL = -0.0609; Cm = -0.0556; CD = 0.01210; CDp = 0.00579; Top Xtr = 0.9336; Bot Xtr = 0.4628 )
- *NACA4412 at Re = 50,000*
  - 11.5° converges only from below ( CL = 1.3550; Cm = -0.0442; CD = 0.04837; CDp = 0.03909; Top Xtr = 0.2135; Bot Xtr = 1.0000 )
  - 15° doesn’t converge from top or bottom
  - 15.5°  converges only from above ( CL = 0.6802; Cm = -0.0656; CD = 0.17902; CDp = 0.17183; Top Xtr = 0.2945; Bot Xtr = 1.0000 )
- *NACA4412 at Re = 200,000*
  - 11° converges only from below ( CL = 1.3657; Cm = -0.0545; CD = 0.02976; CDp = 0.02180; Top Xtr = 0.0993; Bot Xtr = 1.0000 )
- *S1223 at Re = 50,000*
  - 5° converges only from above ( CL = 0.8919; Cm = -0.2331; CD = 0.12569; CDp = 0.11922; Top Xtr = 0.7594; Bot Xtr = 0.7244 )
  - 11.5° from below/above ( CL = 1.2257; Cm = -0.2370; CD = 0.19334; CDp = 0.18576; Top Xtr = 0.4738; Bot Xtr = 1.0000 )
  - 16° from below/above ( CL = 1.3706; Cm = -0.2553; CD = 0.24659; CDp = 0.23972; Top Xtr = 0.3419; Bot Xtr = 1.0000 )
- *S1223 at Re = 100,000*
  - 12° converges only from below ( CL = 1.4851; Cm = -0.2012; CD = 0.13999; CDp = 0.13431; Top Xtr = 0.3098; Bot Xtr = 1.0000 )
  - 12.5° converges only from above ( CL = 1.4966; Cm = -0.2006; CD = 0.14409; CDp = 0.13852; Top Xtr = 0.2941; Bot Xtr = 1.0000 )
  - 14.5° converges only from below ( CL = 1.5944; Cm = -0.1946; CD = 0.15006; CDp = 0.14491; Top Xtr = 0.2465; Bot Xtr = 1.0000 )
- *SD7037 at Re = 50,000*
  - 13° converges only from above ( CL = 0.8768; Cm = -0.0842; CD = 0.16351; CDp = 0.15622; Top Xtr= 0.8768; Bot Xtr = 1.0000 )
  - 13.5° converges only from above ( CL = 0.8742; Cm = -0.0869; CD = 0.16979; CDp = 0.16254; Top Xtr = 0.2952; Bot Xtr = 1.0000 )
- *SD7037 at Re = 200,0000*
  - -3.5° converges from below/above ( CL = -0.1101; Cm = -0.0678; CD = 0.01804; CDp = 0.01070; Top Xtr = 0.9598; Bot Xtr = 0.0352 )


**Discussion**  

When comparing how well each airfoil performed relative to itself at different Re, each airfoil with the exception of S1223 performed better at a higher Re. At a higher Re, cl typically increased while cd min decreased at each alpha by a factor ranging from 67% to 80% (Figure 2.0-2.5, Table 7.0-7.3). This is consistent with thinner boundary layers leading to increased resistance to flow separation at high Re. Consequently, this also translated to a higher angle of attack at maximum sampled cl and overall more lift as seen in Tables 7.0-7.3. Frequency of laminar separation bubbles appear to have decreased as well (Table 1.0-6.3). However S1223 appeared to deviate from this trend because much of S1223's data was not reliable. In Figure 2.4, it can be seen that S1223 had a higher cl curve at Re = 200,000 compared to Re = 500,000 (Figure 2.4). 

At Re = 100,000, the six airfoils traded off lift, drag, efficiency, and stall angle in many different ways. When analyzing the trade off between lift and drag, it was clear that lift and drag directly varied with each other. S1223 and NACA4412 had the two highest cl max with cl max = 2.0234 and cl max = 1.4492 respectively (Table 7.1). However, observing their cd min also revealed that S1223 and NACA4412, while having the two highest cl max relative to the other airfoils (AG35, E387, NACA2412, SD7037), also had the two highest cd min with cd min = 0.02239 and cd min = 0.01746 respectively (Figure 1.1, Table 7.1). A higher cd min such as the one exhibited by NACA4412 and S1223 could be caused by their high camber (4% for NACA4412 and 8% for S1223) leading to a laminar separation bubble forming close to the leading edge, and causing the flow to become predominantly turbulent. Their geometric shapes helped produce high lift with its high camber at the expense of high drag. Low cd min and low drag such as seen from AG35 and SD7037 were most likely caused by their low camber (2.4% for AG35 and 2.5% for SD7037), which are designed to help keep velocity constant throughout the majority of the airfoil (Table 7.1). High camber helped increase lift while increasing drag at the same time. Low camber helped decrease drag while decreasing lift at the same time. When choosing between these two tradeoffs, it will depend on the specific application and goals of the aircraft. A general trend emerged: as cl max increased, cd min generally increased as well. However, NACA2412 at Re = 100,000 might require further investigation as NACA2412 appears to deviate from this trend slightly. As a result of this tradeoff between lift and drag, higher cl max did not always lead to higher efficiency. Maximum efficiency depends on the ratio between cl and cd so a sole high value of cl max does not determine efficiency (Figure 3.4). Even though S1223 had the highest max cl, it also had a higher corresponding drag at each alpha leading to the third lowest max cl/cd (Figure 1.4, Figure 3.1). This requires a careful balance between lift and drag at each angle to optimize efficiency which E387 manages to achieve (Figure 1.2). However, this high max cl/cd comes at the price of a lower safety margin. Let the safety margin is defined as the difference between the angle at which the max cl/cd occurs and the stall angle. Note the stall angle for S1223 is estimated to be at 11.5° which differs from the usual procedure of taking the angle at cl max as stall angle for this study. The safety margins (SM) ranked from greatest to least is S1223 (SM = 9.5°), SD7037 (SM = 6.5°), NACA4412 (SM = 6°), NACA2412 (SM = 5°), AG35 (SM = 4.5°), and E387 (SM = 3.5°) (Table 7.1). Taking a look at these rankings will reveal that as the safety margin decreased, the max cl/cd generally increased with the exception of NACA2412 and AG35’s max cl/cd. Further analysis will have to be performed with NACA2412 and AG35 to determine whether they fit into this trend. However, it can be inferred that max cl/cd trades off with safety margin in an inverse relationship. As the airfoil becomes more and more efficient, it is forced to conform to a narrower range of angles or stall could possibly occur. Stall behavior displays no specific pattern with lift, drag, or efficiency. E387 and SD7037 both reached a max cl of about 1.31 but E387’s cl drops abruptly while SD7037’s cl drops more smoothly after their relative stall angles (Figure 1.2, Figure 1.3). In addition to having similar max cl, E387 and SD7037 also had relatively similar cd min (difference = 0.00044) despite exhibiting opposite stall behavior demonstrating that minimum drag does not seem to impact stall behavior as well (Table 7.1). Efficiency wise, even though E387 and AG35 display similar stall behaviors where cl drops abruptly after its stall angle, E387 has a significantly higher max cl/cd compared to AG35’s max cl/cd (Figure 1.2, Figure 1.5, Table 7.1). Conversely, even though AG35 and NACA2412 had essentially equivalent max cl/cd, AG35’s cl decreased more abruptly relative to NACA2412’s drop in cl after stall (Figure 1.0, Figure 1.5, Table 7.1).

*Potential Applications of each Airfoil at Re = 100,000:*

NACA4412 and S1223 had the two highest cl max at Re = 100,000 (Table 7.1). The maximum lift coefficient varies inversely with the square of stall speed so as lift increases, stall speed decreases. As a result, NACA4412 and S1223 would have the lowest stall speed out of all the airfoils studied. Their high cl max will also allow NACA4412 and S1223 to both carry particularly heavy loads. Their strengths in low stall speed and heavy loading weight would make NACA4412 and S1223 potentially useful for small cargo aircafts that require short takeoffs and landings in addition to maximizing the amount of cargo transported.
E387 and SD7037 would be most useful for long-range cruise in drones and light UAVs that want to specifically prioritize reducing fuel consumption due to their high max cl/cd combined with their relatively low cd min (Table 7.1). Since E387 has the highest max cl/cd, it is also able to glide the furthest from a given height. Even though NACA4412 does have a similar max cl/cd (max cl/cd = 55.35), its cd min (cd min = 0.01746) makes NACA4412 not the most suitable airfoil for prioritizing fuel consumption (Table 7.1). Under the assumption that an airfoil will travel at an angle of attack that is most efficient (angle at max cl/cd), a potential downside is that E387 might be especially prone to sudden losses in lift if a wind gust caused the angle of attack to exceed 11° due to its low safety margin of 3.5° (Table 7.1). 
AG35 had the lowest max cl/cd, so it is the least aerodynamically efficient and there not the most suitable for long time flight. Furthermore, AG35 also had a low cl max leading to a high stall speed. Even though AG35 does not necessarily have a high max cl, it makes up for the low max cl through its low cd from around -4° to 7.5° (Figure 3.1). These characteristics of AG35 heavily support fast speedy flight where time matters more than energy efficiency in order to take advantage of its low cd min.
At Re = 100,000 NACA2412 does not stand out in any of the aerodynamic quantities so NACA2412 may be suitable for general purpose applications that do not require any extreme high lift, low drag, or max cl/cd (Table 7.1)

Comparisons by max cl/cd were then further made at Re = 50,000, 200,000, and 500,000 to examine how the rankings of each airfoil by max cl/cd changed as Re changed. At each Re starting from 50,000 and advancing onto Re = 100,000, 200,000 and 500,000, NACA4412 specifically had larger increases in max cl/cd compared to the other airfoils (AG35, E387, NACA2412, SD7037, S1223) (Tables 7.0-7.3). These large increases supports the idea that NACA4412 is especially sensitive to different Re environments compared to the other airfoils (AG35, E387, NACA2412, SD7037, S1223). On the other hand, NACA2412’s max cl/cd is least affected by the Re environments from 50,000, 100,000, 200,000, and 500,000. Its max cl/cd increased the least at Re = 50,000, 100,000, 200,000, and 500,000 (Tables 7.0-7.3). At Re = 500,000, S1223’s outlier of max cl/cd may reflect a change in boundary-layer behavior, but it needs further investigation to verify. Based on the sampled data for S1223 at Re = 50,000, 100,000, 200,000 and 500,000 and the sudden increase in max cl/cd for S1223 at Re = 500,000, it can be inferred that S1223 might perform better at higher Re numbers, potentially from Re > 500,000 (Tables 7.0-7.3). Further polar sweeps should be obtained for Re > 500,000 to verify this hypothesis.

**Limitations** 

These results are based on XFOIL 6.99 2-D predictions where Mach 0 and Ncrit = 9 are assumed. Since XFOIL only predicts 2-D aerodynamics, scenarios that are present in 3D airfoils such as induced drag and wingtip vortices are ignored. Furthermore, the XFOIL simulation was limited to an alpha that ranged from -4° to 16°. The most significant limitation however were the non-converged angles. Angles that did not converge were the most likely cause of sudden changes in the lift curves (Figure 2.3, Figure 2.4, Figure 3.0, Figure 3.1). In addition, predictions such as stall angle were not validated against other experiments. Throughout this study, the stall angle was assumed to be synonymous with the angle of attack at the highest max cl/cd but validating this against other similar research would help increase confidence in the comparisons and airfoil rankings.

**Conclusions** 

This study helped demonstrate that there was no single airfoil that performed the best in all the aerodynamic aspects: lift, drag, stall behavior, and efficiency. Each airfoil excelled in its own specific scenarios and had specific potential applications such as for cargo aircrafts and long range cruise aircrafts. As Re changed from Re = 50,000 to Re = 100,000, Re = 100,000 to Re = 200,000, and Re = 200,000 to Re = 500,000, five of the airfoils AG35, E387, NACA2412, NACA4412, and SD7037 performed better with lower cd min and higher cl. S1223’s cd min did decrease as Re increased but cl seemed to also decrease instead of an expected increase from Re = 200,000 to Re = 500,000 (Figure 2.4). At Re = 100,000, higher cl directly varied with the cd leading to the conclusion that a solely high value of max cl or a solely low value of cd min does not relate directly to efficiency. In addition, the safety margin typically decreased as max cl/cd increased.

The difficulties working with low Re was also clearly revealed throughout this study. The graphs of Re = 50k has numerous jagged and abrupt changes such as at 0° and 4° for S1223 and at 10° for NACA4412 (Figure 3.0). However as Re increases, the amount of jags and abrupt changes decreases and the curves grow smoother and smoother as seen in Re = 500k (Figure3.3). At Re = 50,000, AG35, E387, NACA4412, NACA2412, SD7037, S1223 all have at least one non converged points but as Re increases, the amount of non converged angles decreases. At Re = 500,000, only E387 contains non converged points at -4° and 14.5°.

Throughout Re = 50,000, 100,000, 200,000, and 500,000, E387 was the most promising airfoil when ranking by efficiency. At Re = 50,000, 100,000, and 200,000, E387 consistently ranked first in max cl/cd. However, at Re = 500,000 S1223 suddenly ranked first in max cl/cd. Even though S1223’s max cl/cd increased abruptly by a significant amount, S1223 only ranked first at Re = 500,000 whereas E387 ranked first at Re = 50,000, 100,000, and 200,000. Thus E387 was determined to be the most promising airfoil at Re = 50,000, 100,000, 200,000, and 500,000. For Re > 500,000, S1223 could very well outperform E387 although further simulations would need to be ran.
