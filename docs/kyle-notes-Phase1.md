Further Information on Key Terms:

Lift:
  - Newton's Third Law: airfoil deflects air downwards pushing the air down which in turn pushes airfoil back up
  - Bernoulli's Equation: there is faster flow over top of airfoil compared to bottom which creates pressure difference lifting the airfoil up

Drag:
  - Force acting parallel to the direction of the flow that interacts with the airfoil
  - Opposes motion

Airfoil Geometry:
  - Camber, thickness, and chord line all work together to determine how efficiently lift can be produced and also how much drag is produced
  - Airfoil camber and angle of attack help produce lift

Reynolds Number:
  - High Re indicate much higher inertial forces compared to viscous forces
  - Low Re indicate much lower inertial forces compared to inertial forces
  - Re depends on the length, fluid velocity, fluid density, and dynamic viscosity; Re = (Rho * V * L) / μ
    
XFOIL Plot for NACA 0012 at Re = 100k:
<img width="1104" height="855" alt="Screenshot 2026-06-28 at 6 12 53 PM" src="https://github.com/user-attachments/assets/9113a95f-aabc-4f39-a171-f588340f23aa" />
  - The x-axis represents the relative location along the airfoil
  - The y-axis represents pressure coefficient (Cp)
    - A negative Cp indicates lower pressure which can be seen by the top of the airfoil in blue having a negative Cp most of the time along the airfoil until the trailing edge
    - A positive Cp indicates higher pressure which can be seen by the bottom of the airfoil in red having a positive Cp most of the time along the airfoil until the trailing edge
  - The Cp plot tells me about the pressure difference between the top and bottom of the airfoil at any position along the airfoil. If the blue line is ever above the red line, there is a lower pressure on the top of the      airfoil compared to the bottom of the airfoil generating lift. The bigger the distance between the blue and red curve, the more pressure different there is and thus the more the lift is generated at that position on       the airfoil. By looking at the Cp plot, you can observe that max pressure difference occurs near the leading edge of airfoil, and the minimum pressure difference occurs along the trailing edge of the airfoil.
