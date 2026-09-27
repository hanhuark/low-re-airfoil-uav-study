**Conditions**

Re = 100k

Viscous Mode

Iter = 500

Angle of attack: -4° to 16° with step of 0.5°


**Laminar Separation Bubble**: small pocket of circulating air that forms on airfoil where the airflow/boundary layer peels away for a bit at the separation point. While the airflow is separated this is known as **transition phase**. The turbulent air sometimes reattaches at the **reattachment point**. If the turbulent flow does not reattach the airfoil enters **stall** and there is a huge drop in lift.

**Types of Stall**: 
1. Trailing Edge Stall: Transition point slowly moves closer and closer to leading edge
2. Laminar Bubble Separation Stall: Laminar separation bubble occurs at separation point and airflow does not reattach

**Torsional Stiffness**: how resistant something is to twisting

**Airflow Diagram**:
<img width="4000" height="2250" alt="Airflow Diagram" src="https://github.com/user-attachments/assets/571675f3-c3b6-4582-ad90-4e874042eb86" />


**NACA2412**  [NACA2412_Re100k_sweep.txt](https://github.com/user-attachments/files/32693187/NACA2412_Re100k_sweep.txt)


<img width="1106" height="853" alt="NACA2412_sweep" src="https://github.com/user-attachments/assets/a09bd83e-667f-4870-9dcf-54dab4d74c04" />
<img width="642" height="486" alt="NACA2412_Re100k_CL_CDgraph" src="https://github.com/user-attachments/assets/466f3ead-7150-4e5c-a71b-7c6cdde7ae7f" />

_Stall angle and post-stall behavior:_ NACA2412 stall angle is estimated to be at 12° from the XFOIL data. After stalling, the CL gradually eases downwards from 12°-13.5° before dropping abruptly. Note that at XFOIL could not converge to a solution at alpha = 15°. There is also a relative larger rate of change in Top_Xtr from 7°-8.5° compared to the rate preceding and following that interval but lift does not seem to be affected.

_Thickness, structural feasibility, and manufacturing practicality:_ NACA2412 is one of the most widely used airfoils, often appearing on the Cessna 172 and other lightweight aircraft. The maximum thickness of NACA 2412 is 12% of the chord length, making it a moderately thick airfoil. The moderate thickness of 12% allows for spars that are relatively tall, in addition to fuel compartments, wires, and other fundamental components of an aircraft. The tall spars will help decrease the force that each cap has to carry, reducing the materials and costs required while also decreasing the weight of the wings. NACA2412 can be manufactured extremely easily and accurately each time due to its analytically defined shape.


**NACA4412** [NACA4412_Re100k_sweep.txt](https://github.com/user-attachments/files/32693215/NACA4412_Re100k_sweep.txt)

<img width="1104" height="856" alt="NACA4412_sweep" src="https://github.com/user-attachments/assets/72bc6f60-5e1f-407f-9fb7-6a08a631c4f8" />
<img width="640" height="480" alt="NACA4412_Re100k_CL_CDgraph" src="https://github.com/user-attachments/assets/efbf1606-9aae-4201-b8a3-9d41cfa27d22" />

_Stall angle and post-stall behavior:_ NACA4412 stall angle is estimated to be at 15° from the XFOIL data. The graph of NACA4412 vs CD/CL displays an interesting behavior where the graph looks to have a "double hump." The first time the CL drops is around 9.5° but CL starts increasing again at 12° until it drops again at 15°. There appears to be a laminar separation bubble that causes the dip in lift, but the bubble doesn't grow too long and it appears to reattach to the airfoil causing CL to start increasing again until 15° where the actual stall occurs. This can be reinforced by looking at the Top_Xtr values at 9.5°, 10°, and 10.5° where the Top_Xtr is 0.3507, 0.2909, and 0.2239 respectively. The rate at which Top_Xtr changes per +0.5° preceding and following the 9.5°-10.5° interval was around -0.4 and -0.1 respectively compared to an abrupt around -0.65/+0.5°  in the 9.5°-10.5° interval. This higher rate of Top_Xtr in this interval signifies the separation point has become further upstream than the natural transition point and most likely a laminar separation bubble.

_Thickness, structural feasibility, and manufacturing practicality:_ NACA4412 has the same max thickness as NACA2412 (12%). It is almost structurally the same as NACA2412, except that NACA4412 has double the camber (4%) of NACA2412's camber (2%). This causes NACA4412's pitching moment to be greater than NACA2412's pitching moment in magnitude, leading to a higher required force to counteract this pitching moment. Similarly to NACA2412, NACA4412 can be manufactured quite easily using many different methods.
 
**E387** [E387_Re100k_sweep.txt](https://github.com/user-attachments/files/32693244/E387_Re100k_sweep.txt)

<img width="1106" height="855" alt="E387_sweep" src="https://github.com/user-attachments/assets/90a86cbe-b26c-49f5-9e7b-97d44aee4eae" />
<img width="640" height="480" alt="E387_Re100k_CL_CDgraph" src="https://github.com/user-attachments/assets/91569f23-8015-4b68-9395-360eadcb2d67" />

*Stall angle and post-stall behavior*: E387 stall angle is estimated to be at 11° from the XFOIL data. The graph of E387 vs CD/CL also displays a behavior similar to NACA4412 where the graph looks to have a "double hump." The first time the CL drops is around 8° but CL starts increasing again at 9.5° until it drops at 11°. Similarly to NACA4412, there appears to be a laminar separation bubble but the rate of change of Top_Xtr is noticeably more different for this airfoil. The rate of change of Top_Xtr during the interval where CL first drops (8°-8.5°) is around -1.7/+5° compared to -0.2/+0.5° preceding this interval and -0.1/+5 following this interval. It is likely that the laminar separation bubble also reattached via turbulent airflow because CL keeps increasing until 11°. After the stall angle of 11°, CL decreases gradually but from 13.5°-14°, CL drops a whole 25%.

*Thickness, structural feasibility, and manufacturing practicality:* The E387 has a maximum thickness of 9.1% and is thus thinner compared to the NACA 4412 and NACA 2412. A direct consequence of being thinner is that the spars have to be shorter in height to fit inside the airfoil. The force each cap has to carry is thus greater, and greater amounts of material have to be used. Perfection in the manufacturing of this airfoil is required. The E387 is considered to be a laminar airfoil, so small rivet protrusions and imperfections cannot be present, or there could be significant disruptions to airflow.

**SD7037** [SD7037_Re100k_sweep.txt](https://github.com/user-attachments/files/32693245/SD7037_Re100k_sweep.txt)

<img width="1107" height="858" alt="SD7037_sweep" src="https://github.com/user-attachments/assets/2d2a9baf-e8a9-4958-a7ee-db413351b77d" />
<img width="640" height="480" alt="SD7037_Re100k_CL_CDgraph" src="https://github.com/user-attachments/assets/d33223f0-ef06-4679-a5ee-930fa68d5a21" />

_Stall angle and post-stall behavior:_ SD7037 stall angle is estimated to be at 12° from the XFOIL data. After 12°, CL drops at an increasingly rapid rate with the exception being 15.5°-16° where CL drops significantly. CD continues to increase.

_Thickness, structural feasibility, and manufacturing practicality:_ The SD7037's maximum thickness is 9.2%, similar to the E387. Similarly to the E387, the SD7037 will also require more material to strengthen the spars. The trailing edge of this airfoil is incredibly thin, making it susceptible to damage. Since the SD7037 is also considered a laminar airfoil, perfection is also required during manufacturing. Common manufacturing methods include using CNC molded composites and hot-wire foam cutting, which are both very practical.



**Reasoning For Airfoils**: NACA2412 and NACA4412 are both conventional standard classic airfoils that have been thoroughly tested. While it is not optimal to use NACA2412 and NACA4412 in low Re environments, some small UAVs still utilize NACA2412 and NACA4412. On the other hand SD7037, and E387 are specifically known to be designed for low Re environments and are commonly used in aircrafts such as sail planes and UAVs. 

**Pitching Moment**: torque caused by uneven pressure distribution around the airfoil 
      -C_m = M / ( 1/2 * rho * V^2 * S * c) where c = chord long, rho = air density, V = velocity, S = wing area, M = moment
     
      -Geometry of asymmetric cambered airfoils influence pitching moment the most
     
      -Positive: leading edge points up
      
      -Negative: leading edge points down
    
Note: Stall angle here is an XFOIL-based estimate from the maximum CL point, not a confirmed experimental stall angle.

| Airfoil    | CLmax | Stall Angle | CDmin   | Max L/D | Pitching Moment |
|------------|-------|-------------|---------|---------|-----------------|
| NACA2412   | 1.276 | 12°         | 0.01551 |  50.17  |                 |
| NACA4412   | 1.449 | 15°         | 0.01746 |  55.35  |                 |
| E387       | 1.312 | 11°         | 0.01419 |  60.81  |                 |
| SD7037     | 1.308 | 12°         | 0.01463 |  55.12  |                 |

**Interpretation of Metric Table**: 
NACA2412's max L/D of 50.17 and CL max of 1.276 are the lowest among the other airfoils NACA4412, E387, and SD7037. However NACA2412's CD min of 0.01551 and stall angle of 12° sit in between other airfoil's CD min. This indicates a moderate aerodynamic efficiency for NACA2412, although this is not the best among the other airfoils.

Arguably for NACA4412, the benefits outweigh the cons and NACA4412 is, overall, more aerodynamically efficient than NACA2412. NACA4412 produces the highest CL max of 1.449 while also having the highest stall angle with a middle range max L/D compared to the other airfoils at 55.35 at the expense of around 0.02-0.03 more coefficient of drag compared to the other airfoils. NACA4412's high camber (4%) causes a laminar separation bubble to form close to the leading edge and causing the flow to become predominantly turbulent that leads to high drag. More fuel would be consumed for this airfoil due to its moderate max L/D. Even though NACA4412's high stall angle is traded off to peak efficiency, NACA4412's high stall angle makes this a safer airfoil in the event of a wind gust or sudden changes in the angle of attack. Furthermore, its high CL max means that the minimum takeoff speed and minimum stall speed are reduced. NACA4412 can be applicable for aircraft that operate in small airports that don't have the longest runways and operations that require high lift/high angles of attack, and low speed maneuvers.  

E387 produces a mid range CL max of 1.312, has a stall angle of 11°, and also has the lowest CD min of 0.01419 while also having the highest max L/D making it aerodynamically efficient. Similarly, the SD7037 has a CL max of 1.308, CD min of 0.01463, max L/D of 55.12, and a stall angle of 12°. Both E387 and SD7037 have, among the airfoils studied, the highest max L/D and also lowest min CD at the cost of having a relatively lower stall angle. This is caused by the design of the airfoil, which they are designed to help keep velocity at constant through the majority of the airfoil. Keeping velocity constant helps minimize drag by minimizing pressure changes. E387 and SD7037 would be ideal for drones and light UAVs that want to specifically prioritize reducing fuel consumption. However since E387 and SD7037 have low stall angles, they would be especially prone to sudden losses in lift if a wind gust caused the angle of attack to exceed 11°-12°. 
