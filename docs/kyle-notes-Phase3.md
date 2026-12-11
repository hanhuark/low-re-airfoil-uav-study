**Conditions**

Re = 100k

Viscous Mode

Iter = 500

Angle of attack: -4° to 16° with step of 0.5°


**Laminar Separation Bubble**: small pocket of circulating air that forms on airfoil where the airflow/boundary layer peels away for a bit at the separation point. While the airflow is separated this is known as **transition phase**. The turbulent air sometimes reattaches at the **reattachment point**. If the turbulent flow does not reattach, the airfoil enters **stall** and there is a huge drop in lift.

**Types of Stall**: 
1. Trailing Edge Stall: Transition point slowly moves closer and closer to leading edge
2. Laminar Bubble Separation Stall: Laminar separation bubble occurs at separation point and airflow does not reattach

**Torsional Stiffness**: how resistant something is to twisting

**Airflow Diagram**:
![Airflow Behavior Diagram](/figures/Airflow%20Behavior%20Diagram.png)


**NACA2412**  [NACA2412_Re100k_sweep.txt](../results/phase3/NACA2412_Re100k_sweep.txt) 

Note: 

      - Convergence at alpha = 15° is path dependent. Upwards sweep to alpha = 15° leads to no convergence but downward sweep to alpha = 15° leads to convergence where CL = 0.6439, CD = 0.16793, CDp = 0.16280, Cm = -0.0327, Top_Xtr = 0.1526, Bot_Xtr = 1.0000. However, this was not included into the raw XFOIL polar data for NACA2412 at Re = 100k.

![NACA2412 post-stall behavior at Re = 100,000](../figures/NACA2412_Re100k_poststall.png)

_Stall angle and post-stall behavior:_ NACA2412 stall angle is estimated to be at 12° from the XFOIL data. After stalling, the CL gradually eases downwards from 12°-13.5° before dropping abruptly.  There is also a relative larger rate of change in Top_Xtr from 7°-8.5° compared to the rate preceding and following that interval but lift does not seem to be affected.

_Thickness, structural feasibility, and manufacturing practicality:_ NACA2412 is one of the most widely used airfoils, often appearing on the Cessna 172 and other lightweight aircraft. The maximum thickness of NACA2412 is 12% of its chord length, making it a moderately thick airfoil. The moderate thickness of 12% allows for spars that are relatively tall, in addition to fuel compartments, wires, and other fundamental components of an aircraft. The tall spars will help decrease the force that each cap has to carry, reducing the materials and costs required while also decreasing the weight of the wings. NACA2412 can be manufactured extremely easily and accurately each time due to its analytically defined shape.


**NACA4412** [NACA4412_Re100k_sweep.txt](../results/phase3/NACA4412_Re100k_sweep.txt)

![NACA4412 post-stall behavior at Re = 100,000](../figures/NACA4412_Re100k_poststall.png)

_Stall angle and post-stall behavior:_ NACA4412 stall angle is estimated to be at 15° from the XFOIL data. The graph of NACA4412 vs CD/CL displays an interesting behavior where the graph looks to have a "double hump." The first time the CL drops is around 9.5° but CL starts increasing again at 12° until it drops again at 15°. There appears to be a laminar separation bubble that causes the dip in lift, but the bubble doesn't grow too long and reattachs to the airfoil causing CL to start increasing again until 15° where the actual stall occurs. This can be reinforced by looking at the Top_Xtr values at 9.5°, 10°, and 10.5° where Top_Xtr = 0.3507, 0.2909, and 0.2239 respectively. The rate at which Top_Xtr changes per +0.5° preceding and following the 9.5°-10.5° interval was around -0.4 and -0.1 respectively compared to an abrupt around -0.65/+0.5°  in the 9.5°-10.5° interval. This higher rate of change of Top_Xtr in this interval can potentially signify that the separation point has become further upstream than the natural transition point and most likely resulted in a laminar separation bubble. However, this is only a possibility and not for certain.

_Thickness, structural feasibility, and manufacturing practicality:_ NACA4412 has the same max thickness as NACA2412 (12%). It is almost structurally the same as NACA2412, except that NACA4412 has double the camber (4%) of NACA2412's camber (2%). This causes NACA4412's pitching moment to be greater than NACA2412's pitching moment in magnitude, leading to a higher required force to counteract this pitching moment. Similarly to NACA2412, NACA4412 can be manufactured quite easily using many different methods from CNC machining and hot wire foam cutting to composite manufacturing.
 
**E387** [E387_Re100k_sweep.txt](../results/phase3/E387_Re100k_sweep.txt)

![E387 post-stall behavior at Re = 100,000](../figures/E387_Re100k_poststall.png)

*Stall angle and post-stall behavior*: E387 stall angle is estimated to be at 11° from the XFOIL data. The graph of E387 vs CD/CL also displays a behavior similar to NACA4412 where the graph appears to have a "double hump." The first time the CL drops is around 8° but CL starts increasing again at 9.5° until it drops at 11°. Similarly to NACA4412, there appears to be a laminar separation bubble but the rate of change of Top_Xtr is noticeably more different for this airfoil. The rate of change of Top_Xtr during the interval where CL first drops (8°-8.5°) is around -1.7/+0.5° compared to -0.2/+0.5° preceding this interval and -0.1/+0.5° following this interval. It is likely that the laminar separation bubble also reattached via turbulent airflow because CL keeps increasing until 11°. After the stall angle of 11°, CL decreases gradually but from 13.5°-14°, CL drops a whole 25%.

*Thickness, structural feasibility, and manufacturing practicality:* The E387 has a maximum thickness of 9.1% of its chord length and is thus thinner compared to the NACA 4412 and NACA 2412. A direct consequence of being thinner is that the spars have to be shorter in height to fit inside the airfoil. The force each cap has to carry is thus greater, and greater amounts of material are required. Perfection in the manufacturing of this airfoil is required. The E387 is considered to be a laminar airfoil, so small rivet protrusions and imperfections cannot be present, or there could be significant disruptions to airflow.

**SD7037** [SD7037_Re100k_sweep.txt](../results/phase3/SD7037_Re100k_sweep.txt)

![SD7037 post-stall behavior at Re = 100,000](../figures/SD7037_Re100k_poststall.png)

_Stall angle and post-stall behavior:_ SD7037 stall angle is estimated to be at 12° from the XFOIL data. After 12°, CL drops at an increasingly rapid rate with the exception being 15.5°-16° where CL drops significantly. CD continues to increase.

_Thickness, structural feasibility, and manufacturing practicality:_ The SD7037's maximum thickness is 9.2% of its chord length, similar to the E387. Similarly to the E387, the SD7037 will also require more material to strengthen the spars. The trailing edge of this airfoil is incredibly thin, making it susceptible to damage. Since the SD7037 is also considered a laminar airfoil, perfection is also required during manufacturing. Common manufacturing methods include using CNC molded composites and hot-wire foam cutting, which are both very practical.

**S1223** [S1223_Re100k_sweep.txt](../results/phase3/S1223_Re100k_sweep.txt) 

Note: 
       
       - Convergence at alpha = 12° is path dependent. Upward sweep to alpha = 12° leads to no convergence but downward sweep to alpha = 12° leads to a convergence where CL = 1.4851, CD = 0.13999, CDp = 0.13431, Cm = -0.2012, Top_Xtr = 0.3098, Bot_Xtr = 1.0000. 
       
       - Convergence at alpha = 12.5° is path dependent. Upward sweep to alpha = 12.5° leads to no convergence but downward sweep to alpha ‎= 12.5° leads to a convergence where CL = 1.4966, CD = 0.14409, CDp = 0.13852, Cm = -0.2006 , Top_Xtr = 0.2941, Bot_Xtr = 1.0000.
      
       - Convergence at alpha = 14.5° is path dependent. Upward sweep to alpha = 14.5° leads to no convergence but downward sweep to alpha ‎= 14.5° leads to a convergence where CL = 1.5944, CD = 0.15006,  CDp = 0.14491, Cm = -0.1946 , Top_Xtr = 0.2465, Bot_Xtr = 1.0000. 

However, these data were not included into the raw XFOIL polar data for S1223 at Re = 100k.


![S1223 post-stall behavior at Re = 100,000](../figures/S1223_Re100k_poststall.png)

_Stall angle and post-stall behavior:_ S1223 stall angle is estimated to be 11.5° although that estimate is made with low confidence. The graph of CL and CD vs alpha exhibits lots of abnormalities. CL increases linearly from alpha = -1° to alpha = 10° but at alpha = 10° to alpha = 11.5° there is a sharp drop in CL before increasing again, possibly due to a laminar separation bubble reattaching. From alpha = 11.5° to alpha = 13.5°, CL continue to drop sharply while CD increases sharply. However following alpha = 13.5°, CL still continues to rise which is strange and could be attributed to XFOIL creating a different solution branch. This whole graph is not the most reliable due to numerous missing data points at alpha = 12°, 12.5°, and 14.5°. The missing data point at 14.5° could have been a cause for why CL increases after alpha = 14.5° even though it should theoretically decrease. 

_Thickness, structural feasibility, and manufacturing practicality:_ The S1223 has a max thickness of 12.1% of its chord length which is similar to the thickness for NACA4412/NACA2412. Since S1223 has a relatively high thickness similar to NACA2412/NACA4412, less materials are required for the spars. The pitching moment is considerably higher as well with Cm = -0.28 from alpha = 0° to alpha = 5° and Cm = -0.17 to Cm = -0.27 from alpha = 5° to alpha = 16°. There is a very strong nose - down moment which can increase the torsion that is impacting the airfoil. As a result, the airfoil has to be made strong enough to resist the torsion. Since the S1223 is a highly cambered airfoil, using built-up construction is the hardest. Due to the large concavity of this airfoil, using a foam core to allow the hot wire to trace the airfoil or a molded composite would be easiest.

**AG35** [AG35_Re100k_sweep.txt](../results/phase3/AG35_Re100k_sweep.txt)

![AG35 post-stall behavior at Re = 100,000](../figures/AG35_Re100k_poststall.png)

_Stall angle and post-stall behavior:_ AG35 stall angle is estimated to be at 11° from the XFOIL data. From alpha = 1° to alpha = 11°, CL increases almost perfectly at a linear rate and then starts dropping after alpha = 11° due to stall. CD appears to be exponential where CD barely increases from alpha = -2° to alpha = 2.5° and then starts to increase exponentially after alpha = 2.5°.

_Thickness, structural feasibility, and manufacturing practicality:_ The AG35 has a max thickness of 8.7% of its chord length and is thus the thinnest out of the airfoils used in this study (AG35, NACA2412, NACA4412, SD7037, E387, S1223). The relatively low max thickness of 8.7% brings up some potential concerns such as being more susceptible to torsion and damage in addition to more materials being required to strengthen the spar caps, similar to E387 and SD7037. This thin airfoil would be more suited for low weight cargo. The easiest method of construction of this airfoil is built-up construction because of the flat surfaces across the airfoil. Other methods include CNC hot-wire foam cutting, where a heated wire carefully creates the design you desire, and composite manufacturing which involves combining layers of different materials and resin to create the airfoil. All of these processes involves caution, especially when creating the trailing edge because of its low thickness and fragility. 


**Reasoning For Airfoils**: NACA2412 and NACA4412 are both conventional standard classic airfoils that have been thoroughly tested. While it is not optimal to use NACA2412 and NACA4412 in low Re environments, some small UAVs still utilize NACA2412 and NACA4412. On the other hand SD7037, E387, AG35, and S1223 are specifically known to be designed for low Re environments and are commonly used in aircrafts such as sail planes and UAVs. 

**Pitching Moment**: torque caused by uneven pressure distribution around the airfoil 
      -C_m = M / ( 1/2 * rho * V^2 * S * c) where c = chord long, rho = air density, V = velocity, S = wing area, M = moment
     
      -Geometry of asymmetric cambered airfoils influence pitching moment the most
     
      -Positive: leading edge points up
      
      -Negative: leading edge points down
    
Note: Stall angle here is an XFOIL-based estimate using information about the maximum CL point and also overall trend in the figures depicting CL and CD vs alpha, not a confirmed experimental stall angle.

**Metric Table**

[metric_table.csv](../results/phase3/metric_table.csv)

**Interpretation of Metric Table**: 
Even though NACA2412's CD min of 0.01551 and stall angle of 12° sit in between other airfoil's CD min and stall angle, its max L/D and CL max are the lowest among NACA4412, E387, SD7037, and S1223. NACA2412 has max L/D = 50.17 and CL max = 1.276, comparable to AG35's max L/D = 50.25 and CL max = 1.2383. As a result of NACA2412's low value of max L/D, NACA2412 is not the most efficient airfoil at Re = 100k which makes sense because NACA2412 was not designed to operate in low Re regimes. NACA2412 while although not the most efficient airfoil at Re = 100k, could serve as a simple airfoil for starters that is also easy to build. NACA2412 does not particularly excel at CL max, CD min, or max L/D at Re = 100k.

Arguably for NACA4412, the benefits outweigh the costs and NACA4412 is, overall, more aerodynamically efficient than NACA2412. NACA4412 produces the second highest CL max (CL max = 1.449) while also having the highest stall angle of 15° with a middle range max L/D (max L/D = 55.35) compared to the other airfoils. This comes at the expense of having the second highest CD min (CD min = 0.01746). The higher CD min could be caused by NACA4412's high camber (4%) leading to a laminar separation bubble to form close to the leading edge, causing the flow to become predominantly turbulent. Even though NACA4412's high stall angle is traded off to peak efficiency, NACA4412's high stall angle makes this a safer airfoil in the event of a wind gust or sudden changes in the angle of attack. Furthermore, its high CL max means that the minimum takeoff speed and minimum stall speed are reduced. NACA4412 can be applicable for aircrafts that operate in small airports that don't have the longest runways and operations that require high lift/high angles of attack, and low speed maneuvers.  

E387 produces a mid range CL max (CL max = 1.312), has a stall angle of 11°, and also has the second lowest CD min (CD min = 0.01419). Notably, E387 has the highest max L/D (max L/D = 60.81), significantly higher than all the other airfoil's max L/D. With E387 having the highest max L/D, this renders E387 as arguable the most aerodynamically efficient. The SD7037 has similar statistics with CL max = 1.308, CD min = 0.01463, max L/D = 55.12, and a stall angle of 12°. Both E387 and SD7037 have, among the airfoils studied, one of the highest max L/D and also lowest min CD, with the exception of NACA4412 having a similar max L/D (max L/D = 55.35) and AG35 having an even lower CD min (CD min = 0.01266), at the cost of having a relatively lower stall angle of 11° for E387 and 12° for SD7037. Their low CD min is caused by the design of the airfoil, which are designed to help keep velocity constant throughout the majority of the airfoil. Keeping velocity constant helps minimize drag by minimizing pressure changes. E387 and SD7037 would be most useful for long-range cruise in drones and light UAVs that want to specifically prioritize reducing fuel consumption due to their high max L/D combined with relatively low CD min. Since E387 has the highest max L/D, it is also able to glide the furthest from a given height because glide distance is equal to the product of L/D and usable altitude. Even though NACA4412 does have a similar max L/D (max L/D = 55.35), its CD min (CD min = 0.01746) makes NACA4412 not the most suitable airfoil for prioritizing fuel consumption. A downside is that since E387 and SD7037 have low stall angles, they are especially prone to sudden losses in lift if a wind gust caused the angle of attack to exceed 11°-12°. 

AG35 has the lowest CD min (CD min = 0.01266) but at the cost of having the lowest CL max (CL max = 1.238) and the lowest max L/D (max L/D = 50.14) similar to NACA2412. Even though AG35 has the lowest CD min, looking at the max L/D will reveal that AG35 also has the lowest max L/D, showing that looking at max L/D is more important than just looking at CL max or CD min when evaluating the efficiency of an airfoil. Its stall angle of 11° is similar to the stall angle of E387, NACA2412, S1223, and SD7037 where all their stall angles fall in the 10°-12° region. Since AG35 has the lowest max L/D, it is the least aerodynamically efficient and would not be suitable for long time flights. Furthermore, AG35 having the lowest CD min and high stall speed due to low CL max heavily supports fast speedy flight. As a result, AG35 would be most suitable for fast, short flights where time matters more than energy efficiency. However, a higher speed will also create a higher Re environment where AG35's low drag characteristic might not carry over. In the next phase, testing at different Re environments will reveal whether the low drag characteristic carries over.

S1223 has the highest CL max (CL max = 2.023) but also at the cost of having the highest CD min (CD min = 0.02239) with a max L/D = 52.97. Since S1223 has the highest CL max, S1223 will have the lowest stall speed out of AG35, E387, NACA2412, NACA4412, and SD7037. As a result S1223 would be most optimal for very slow flights and also short takeoffs, similar to NACA4412, although S1223 will have a significantly lower stall speed. In addition, S1223 will be able to carry heavier loads with its high CL max. However the costs also include a very abrupt stall as seen in the figure of CL and CD vs alpha for S1223. CL drops from 1.91 at 13° to 1.52 at 13.5° and CD almost doubles from 0.082 at 13° to 0.153 at 13.5°. Another cost is that while the high camber of S1223 generates lots of lift, it also creates a high pitching nose down moment. Its stall angle of 11.5° is similar to the stall angle of AG35, NACA2412, E387, and SD7037. 

**Overall Trends for AG35, NACA2412, NACA4412, E387, SD7037, S1223 at Re = 100k** 
1. Lift seems to cost drag. For AG35, it has a low CD min, but that also corresponds to a low CL max. However, for S1223, it has an extraordinarily high CL max, but that also comes at the price of also having the highest CD min.
2. Having the lowest CD min does not necessarily correspond to the airfoil being the most aerodynamically efficient. For example AG35 has the lowest CD min, but it also has the lowest max L/D, most likely because its minimum drag also occurs when AG35 has low lift.
3. It is clear that different airfoils are specialized with different tasks, and no airfoil is the "best" in all scenarios.
