** NACA 0012 CL vs Alpha at Re = 100,000 **
<img width="801" height="601" alt="NACA 0012 CL vs Alpha at Re = 100k Fixed" src="https://github.com/user-attachments/assets/5faee087-9427-4ed9-99e6-8cfd5e9e914e" />
Short Interpretation:
The CL grows linearly from an angle of -4° to 10° degrees albeit at a different linear rate. CL grows at the fastest linear rate when the angle of attack is between -1° and 1°. From 1° to around 10°, CL still increases linearly but at a slower rate to a maximum CL of close to 1. From 10° to 12.5°, CL decreases down to around 0.6. From 12.5° to 16°, CL hovers around at 0.7. Intervals where CL is increasing represents that the airflow over the airfoil is still staying attached. For NACA 0012 at Re = 100,000, an angle of attack of 10° appears to be the maximum angle of attack before stall occurs and CL decreases significantly. When the CL decreases, the air flowing over the airfoil is becoming separated and turbulent.

** NACA 0012 Drag Polar Graph at Re = 100,000 **
<img width="800" height="600" alt="NACA 0012 Drag Polar at Re = 100k Fixed" src="https://github.com/user-attachments/assets/f0d7e695-dea8-414a-b6ad-591cc6794dd3" />
Short Interpretation:
Drag polar shows graph between CL and CD with angle of attack serving as a parametric factor. The area on the far left side of the graph represents the "efficient operating" zone. In this "efficient operating" zone, CL is increasing but CD is barely increasing showing that the airflow is closely staying attached to the airfoil. In addition, the L/D ratio is incredibly high on the far left side of the graph. However as CL starts to near 1, CD starts to increase more and more significantly. CD increases most significantly once CL starts decreasing from its maximum and this interval represents the point at which the airfoil is entering stall and airflow is starting to get separated from the airfoil. 


Raw Data Table for NACA 0012 at Re = 100k, iter = 500, sweep from -4° to 16° with step of 0.5° (no abnormal data points)
[Uploading NACA001  
       XFOIL         Version 6.99
  
 Calculated polar for: NACA 0012                                       
  
 1 1 Reynolds number fixed          Mach number fixed         
  
 xtrf =   1.000 (top)        1.000 (bottom)  
 Mach =   0.000     Re =     0.100 e 6     Ncrit =   9.000  9.000
  
   alpha    CL        CD       CDp       CM     Top_Xtr  Bot_Xtr  
  ------ -------- --------- --------- -------- -------- -------- 
  -4.000  -0.5363   0.01519   0.00457   0.0145   1.0000   0.5241  
  -3.500  -0.4954   0.01471   0.00465   0.0178   1.0000   0.5984  
  -3.000  -0.4542   0.01440   0.00481   0.0213   1.0000   0.6715   
  -2.500  -0.4131   0.01429   0.00515   0.0251   1.0000   0.7407  
  -2.000  -0.3730   0.01445   0.00564   0.0294   1.0000   0.8082  
  -1.500  -0.3308   0.01490   0.00628   0.0334   1.0000   0.8739   
  -1.000  -0.2579   0.01573   0.00712   0.0310   1.0000   0.9321   
  -0.500  -0.1333   0.01657   0.00785   0.0172   1.0000   0.9705   
   0.000   0.0000   0.01692   0.00814  -0.0000   1.0000   1.0000   
   0.500   0.1332   0.01657   0.00785  -0.0172   0.9705   1.0000  
   1.000   0.2579   0.01572   0.00712  -0.0310   0.9321   1.0000  
   1.500   0.3307   0.01490   0.00628  -0.0333   0.8739   1.0000   
   2.000   0.3729   0.01445   0.00564  -0.0294   0.8082   1.0000 
   2.500   0.4130   0.01429   0.00515  -0.0251   0.7408   1.0000  
   3.000   0.4541   0.01439   0.00481  -0.0213   0.6715   1.0000  
   3.500   0.4953   0.01470   0.00465  -0.0178   0.5984   1.0000  
   4.000   0.5362   0.01519   0.00457  -0.0145   0.5242   1.0000  
   4.500   0.5759   0.01584   0.00462  -0.0111   0.4463   1.0000  
   5.000   0.6139   0.01674   0.00481  -0.0077   0.3657   1.0000  
   5.500   0.6502   0.01798   0.00523  -0.0042   0.2864   1.0000  
   6.000   0.6861   0.01958   0.00597  -0.0008   0.2202   1.0000  
   6.500   0.7235   0.02144   0.00700   0.0024   0.1749   1.0000  
   7.000   0.7631   0.02352   0.00831   0.0051   0.1448   1.0000  
   7.500   0.8049   0.02583   0.00975   0.0074   0.1241   1.0000  
   8.000   0.8482   0.02879   0.01168   0.0093   0.1089   1.0000  
   8.500   0.8882   0.03151   0.01409   0.0118   0.0976   1.0000  
   9.000   0.9229   0.03558   0.01781   0.0147   0.0899   1.0000  
   9.500   0.9587   0.04018   0.02096   0.0166   0.0835   1.0000  
  10.000   0.9678   0.04585   0.02715   0.0216   0.0803   1.0000  
  10.500   0.9644   0.05254   0.03376   0.0261   0.0775   1.0000  
  11.000   0.9276   0.06137   0.04239   0.0309   0.0780   1.0000  
  11.500   0.8590   0.07282   0.05350   0.0306   0.0801   1.0000  
  12.000   0.8022   0.08903   0.06890   0.0214   0.0827   1.0000  
  12.500   0.6398   0.14211   0.12826  -0.0168   0.1461   1.0000 
  13.000   0.6727   0.14879   0.13338  -0.0149   0.1376   1.0000  
  13.500   0.6512   0.15734   0.14674  -0.0227   0.1304   1.0000  
  14.000   0.7063   0.16591   0.14912  -0.0171   0.1225   1.0000  
  14.500   0.6697   0.17167   0.16614  -0.0287   0.1154   1.0000  
  15.000   0.7045   0.17972   0.17260  -0.0275   0.1096   1.0000  
  15.500   0.6932   0.18605   0.18722  -0.0351   0.1048   1.0000  
  16.000   0.7142   0.19259   0.19613  -0.0367   0.0976   1.0000  
2_Re100k_sweep.txt…]()
