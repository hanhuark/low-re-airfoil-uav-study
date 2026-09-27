[NACA2412_Re100k_sweep.txt](https://github.com/user-attachments/files/32693187/NACA2412_Re100k_sweep.txt)**Condiitons**

Re = 100k

Viscous Mode

Iter = 500

Angle of attack: -4° to 16° with step of 0.5°


**Laminar Separation Bubble**: small pocket of circulating air that forms on airfoil where the airflow/boundary layer peels away for a bit at the separation point. While the airflow is separated this is known as **transition phase**. The turbulent air sometimes reattaches at the **reattachment point**. If the turbulent flow does not reattach the airfoil enters **stall** and there is a huge drop in lift.

**Airflow Diagram**:
[Airflow Diagram.pdf](https://github.com/user-attachments/files/32691478/Airflow.Diagram.pdf)

**NACA2412**  ([Uploading NACA2412_Re100k_sweep.txt…]()

<img width="1106" height="853" alt="NACA2412_sweep" src="https://github.com/user-attachments/assets/a09bd83e-667f-4870-9dcf-54dab4d74c04" />
<img width="642" height="486" alt="NACA2412_Re100k_CL_CDgraph" src="https://github.com/user-attachments/assets/466f3ead-7150-4e5c-a71b-7c6cdde7ae7f" />

Stall angle and post-stall behavior: NACA2412 stall angle is estimated to be at 12° from the XFOIL data. After stalling, the CL gradually eases downwards from 12°-13.5° before dropping abruptly. Note that at XFOIL could not converge to a solution at alpha = 15°. 

Thickness, structural feasibility, and manufacturing practicality: NACA2412 is one of the most widely used airfoils often showing up on the Cessna 172 and other lightweight aircrafts. The max thickness of NACA 2412 is 12% of the chord length making this a moderate thickness airfoil. The moderate thickness of 12% allows for spars that are relatively tall in addition to fuel compartments, wires, and other fundamental components to an aircraft. The tall spars will help decrease the force that each cap has to be carry reducing materials and costs required while also decreasing the weight of the wings. NACA2412 can be manufactured extremely easily and accurately each time due to its analytically-defined shape. This airfoil also has a gentle forward curvature leading to less strict guidelines on things such as the smoothness and rivet protrusions.

**NACA4412**
<img width="1104" height="856" alt="NACA4412_sweep" src="https://github.com/user-attachments/assets/72bc6f60-5e1f-407f-9fb7-6a08a631c4f8" />
<img width="640" height="480" alt="NACA4412_Re100k_CL_CDgraph" src="https://github.com/user-attachments/assets/efbf1606-9aae-4201-b8a3-9d41cfa27d22" />

Stall angle and post-stall behavior: NACA4412 stall angle is estimated to be at 15° from the XFOIL data. The graph of NACA4412 displays an interesting behavior where the graph looks to have a "double hump." The first time the CL drops is around 9.5° but CL starts increasing again at 12° until it drops again at 15°. Similar to NACA2412, there appears to be laminar separation bubble that causes the dip, but the bubble doesn't grow too long and it appears to reattached to the airfoil causing CL to start increasing again until 15° where the actual stall occurs. This can be reinforced by looking 

Thickness, structural feasibility, and manufacturing practicality: NACA4412 has the same thickness as NACA2412 (12%). It is almost structurally the same as NACA2412 except for that fact that NACA4412 has double the camber (4%) of NACA2412's camber (2%). This causes NACA4412 pitching moment to be greater than NACA2412's pitching moment in magnitude leading to a higher required force that needs to counteract this pitching moment. Similarly to NACA2412, NACA4412 can be manufactured quite easily and with many different methods. In addition NACA4412 is forgiving to rivet protrusions and areas that are not smooth.
 
**E387**
<img width="1106" height="855" alt="E387_sweep" src="https://github.com/user-attachments/assets/90a86cbe-b26c-49f5-9e7b-97d44aee4eae" />
<img width="640" height="480" alt="E387_Re100k_CL_CDgraph" src="https://github.com/user-attachments/assets/91569f23-8015-4b68-9395-360eadcb2d67" />

Stall angle and post-stall behavior:

Thickness, structural feasibility, and manufacturing practicality:

**SD7037**
<img width="1107" height="858" alt="SD7037_sweep" src="https://github.com/user-attachments/assets/2d2a9baf-e8a9-4958-a7ee-db413351b77d" />
<img width="640" height="480" alt="SD7037_Re100k_CL_CDgraph" src="https://github.com/user-attachments/assets/d33223f0-ef06-4679-a5ee-930fa68d5a21" />

Stall angle and post-stall behavior: 

Thickness, structural feasibility, and manufacturing practicality:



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
