**Introduction** (Why low-Reynolds-number airfoils matter for small UAVs.

Small UAVs have become more and more prominent through their versatile applications ranging from surveying and 
research to agricultural monitoring. For these applications, majority of the UAVs have relatively small wings and 
low airspeed. As a result these UAVs will operate in low Reynolds number regimes where viscous forces dominate. 
Large conventional airfoils used in commercial airliners will not be viable due to different 
operating Reynolds number. While low Re regimes usually produce laminar flow, the boundary layers are more prone to 
separation under the pressure gradient, leading to frequent laminar separation bubbles which will be seen in this study. 
XFOIL will be used in order to simulate each of the airfoils at specific Re but the unpredictability of low Re 
airflow due increased flow sensitivity will lead to numerous points that do not converge. 

This study will compare six airfoils: four commonly found airfoils for low Re regimes (AG35, E387, SD7037, S1223) 
in addition to two baseline airfoils (NACA2412, NACA4412) using XFOIL to 1) examine how lift, drag, post stall behavior, and 
efficiency change with Reynolds number, 2) highlight potential applications of each airfoil, 3) document where 
solver failed to converge and 4) determine the best overall performing airfoil at each Reynolds number given 
(viscous mode, iter = 500, alpha = -4° to 16° with step of 0.5°).

**Background** (CL, CD, Reynolds number, angle of attack, stall, and CL/CD)

In aerodynamics, the coefficient of lift (CL) is a number used to quantify how effective an airfoil is at producing 
lift. A higher CL represents more lift force that is being generated and vice versa. CL is dependent on the lift 
force, air density, velocity, and the shape of the wing. The coefficient of drag (CD) is a number used to quantify 
how much drag an airfoil is capable of producing. CD is also dependent on the drag force, air density, velocity, and the 
shape of the airfoil. Reynolds number (Re) represents the ratio of inertial forces to viscous forces. Low Re 
represents relatively higher viscous forces and vice versa. The angle of attack (alpha) is defined as the angle 
between the chord line and the direction of airflow. Angle of attack helps generate lift but also eventually starts 
creating more drag than lift at a certain angle of attack. This specific angle of attack is known as the stall angle
and it depends on the airfoil, Re, and flow conditions. The lift to drag ratio (L/D or CL/CD) represents 
the ratio of lift to drag. CL/CD is an especially helpful aerodynamic metric in order to determine the efficiency of
an airfoil. A CL/CD > 1 indicates that there is a higher lift force compared to drag force and vice versa. The 
higher the CL/CD, the more efficient an airfoil is.

**Methods** (Airfoils studied, XFOIL setup, angle-of-attack range, Reynolds numbers)

In this study, we examined AG35 (max thickness = 8.7%), E387 (max thickness = 9.1%), NACA2412 (max thickness = 12%)
, NACA4412 (max thickness = 12%), SD7037 (max thickness = 9.2%), and S1223 (max thickness = 12.1%). Note that airfoils
designed for low Re regimes (AG35, E387, SD7037, S1223) have a considerably lower max thickness compared to the 
baseline airfoils NACA2412 and NACA4412 with the exception of S1223.

XFOIL was operated under the following conditions: viscous mode, iter = 500, alpha = -4° to 16° with step of 0.5° 
and varying Re from Re = 50,000; 100,000; 200,000; and 500,000. The raw XFOIL data was used to create a variety of figures.
The script used to create lift curves for each airfoil at Re = 100,000 can be found at [phase3_poststall_behavior.py](../scripts/phase3_poststall_behavior.py).
The script used to create figures comparing airfoil performance at different Re regimes relative to itself can be found at [phase4a_ReSweep_IndividualAirfoil.py](../scripts/phase4a_ReSweep_IndividualAirfoil.py).

. A metric table with aerodynamic metrics including CL_max, alpha_at_cl_max_deg,	cd_min,	alpha_at_cd_min_deg, cl_cd_max, 
and	alpha_at_cl_cd_max_deg for each Re was created (Table 1, Table 2, Table 3, Table 4, Table 5).

Angles that did not converge were retried by approaching the non converged angle using a previous angle that did converge 
(upwards sweep) and using a succeeding angle that did converge (downwards sweep). When completing the upwards sweep,
alpha was increased in increments of 0.1° starting from a previous converged angle until alpha reached the non converged angle. 
Once alpha reached the non converged angle from the downwards sweep, the new convergence status was recorded whether or not XFOIL managed 
to converge onto a solution. The downwards sweep was completed in a similar fashion. Alpha was decreassed in increments of 0.1° until 
starting from succeeding converged angle until alpha reached the non converged angle. Once alpha reached the non converged angle, the 
new convergence status was recorded whether or not XFOIL managed to converge onto a solution. The new convergence status from both the 
upwards sweep and downwards sweep were both recorded. 




**Results** ( Lift curves, drag polars, CL/CD comparison, and metric table.)

**Discussion**  Tradeoffs between lift, drag, stall behavior, and efficiency.

**Limitations** XFOIL assumptions, convergence issues, and need for validation.

**Conclusions** What was learned and which airfoils looked promising.
