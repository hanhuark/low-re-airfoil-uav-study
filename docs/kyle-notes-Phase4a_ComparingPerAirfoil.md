**Comparison of how well each airfoil performs relative to itself at different Re from Re = 50,000; 100000; 200000; 500000**

**Constant Conditions**

Viscous Mode

Re = 50000, 100000, 200000, 500000

Iter = 500

Angle of attack: -4° to 16° with step of 0.5°


**AG35**

Note:

    - *At Re = 50k* 
      - 12° converges only from below ( CL = 0.8969; Cm = -0.0491; CD = 0.13161; CDp = 0.12458; Top Xtr= 0.1595; Bot Xtr = 1.0000 )

![AG35 CL and CD vs alpha across Reynolds number](../figures/phase4/phase4a/AG35_Re_sweep.png)

**E387**

Note: 

    - *At Re = 50k*
      - 10° converges only from below ( CL = 1.2334; Cm = -0.0403; CD = 0.04924; CDp = 0.03916; Top Xtr = 0.0902; Bot Xtr = 1.0000 )
      - 14° converges from above ( CL = 0.9488; Cm = -0.0878; CD = 0.18004; CDp = 0.17332; Top Xtr = 0.2224; Bot Xtr = 1.0000 )
      - 14° converges from below ( CL = 0.8260; Cm = -0.0649; CD = 0.15928; CDp = 0.15327; Top Xtr = 0.1268; Bot Xtr = 1.0000 )
    - *At Re = 500k*
      - -4° converges from below ( CL = -0.0471; Cm = -0.0839; CD = 0.02031; CDp = 0.01524; Top Xtr = 0.7545; Bot Xtr = 0.0392 )
      - -4° converges from above ( CL = -0.0482; Cm = -0.0793; CD = 0.00670; CDp = 0.00096; Top Xtr = 0.7458; Bot Xtr = 0.0185 )
      - 14.5° converges only from below ( CL = 1.1476; Cm = -0.0369; CD = 0.09205; CDp = 0.08907; Top Xtr = 0.0131; Bot Xtr = 1.0000 )

![E387 CL and CD vs alpha across Reynolds number](../figures/phase4/phase4a/E387_Re_sweep.png)

**NACA2412**

Note: 

    - *At Re = 50k*
      - 12.5° converges only from above ( CL = 0.7415; Cm = -0.0551; CD = 0.15169; CDp = 0.14376; Top Xtr = 0.3131; Bot Xtr = 1.000 )
    - *At Re = 100k*
      - 15° converges only from above ( CL = 0.6439; Cm = -0.0327; CD = 0.16793; CDp = 0.16280; Top_Xtr = 0.1526; Bot_Xtr = 1.0000 )
    - *At Re = 200k*
      - -2.5° converges from above/below ( CL = -0.0609; Cm = -0.0556; CD = 0.01210; CDp = 0.00579; Top Xtr = 0.9336; Bot Xtr = 0.4628 )

![NACA2412 CL and CD vs alpha across Reynolds number](../figures/phase4/phase4a/NACA2412_Re_sweep.png)

**NACA4412**

Notes:

    - *At Re = 50k*
      - 11.5° converges only from below ( CL = 1.3550; Cm = -0.0442; CD = 0.04837; CDp = 0.03909; Top Xtr = 0.2135; Bot Xtr = 1.0000 )
      - 15° (doesn’t converge from top or bottom)
      - 15.5°  converges only from above ( CL = 0.6802; Cm = -0.0656; CD = 0.17902; CDp = 0.17183; Top Xtr = 0.2945; Bot Xtr = 1.0000 )
    - *At Re = 200k*
      - 11° converges only from below ( CL = 1.3657; Cm = -0.0545; CD = 0.02976; CDp = 0.02180; Top Xtr = 0.0993; Bot Xtr = 1.0000 )

![NACA4412 CL and CD vs alpha across Reynolds number](../figures/phase4/phase4a/NACA4412_Re_sweep.png)

**S1223**

Notes:

    - *At Re = 50k*
      - 5° converges only from above ( CL = 0.8919; Cm = -0.2331; CD = 0.12569; CDp = 0.11922; Top Xtr = 0.7594; Bot Xtr = 0.7244 )
      - 11.5° from below/above ( CL = 1.2257; Cm = -0.2370; CD = 0.19334; CDp = 0.18576; Top Xtr = 0.4738; Bot Xtr = 1.0000 )
      - 16° from below/above ( CL = 1.3706; Cm = -0.2553; CD = 0.24659; CDp = 0.23972; Top Xtr = 0.3419; Bot Xtr = 1.0000 )
    - *At Re = 100k*
      - 12° converges only from below ( CL = 1.4851; Cm = -0.2012; CD = 0.13999; CDp = 0.13431; Top Xtr = 0.3098; Bot Xtr = 1.0000 )
      - 12.5° converges only from above ( CL = 1.4966; Cm = -0.2006; CD = 0.14409; CDp = 0.13852; Top Xtr = 0.2941; Bot Xtr = 1.0000 )
      - 14.5° converges only from below ( CL = 1.5944; Cm = -0.1946; CD = 0.15006; CDp = 0.14491; Top Xtr = 0.2465; Bot Xtr = 1.0000 )

![S1223 CL and CD vs alpha across Reynolds number](../figures/phase4/phase4a/S1223_Re_sweep.png)

**SD7037**

Notes:

    - *At Re = 50k*
      - 13° converges only from above ( CL = 0.8768; Cm = -0.0842; CD = 0.16351; CDp = 0.15622; Top Xtr= 0.8768; Bot Xtr = 1.0000 )
      - 13.5° converges only from above ( CL = 0.8742; Cm = -0.0869; CD = 0.16979; CDp = 0.16254; Top Xtr = 0.2952; Bot Xtr = 1.0000 )
    - *At Re = 200k*
      - -3.5° converges from below/above ( CL = -0.1101; Cm = -0.0678; CD = 0.01804; CDp = 0.01070; Top Xtr = 0.9598; Bot Xtr = 0.0352 )

![SD7037 CL and CD vs alpha across Reynolds number](../figures/phase4/phase4a/SD7037_Re_sweep.png)

**Solver Limitations**
Each airfoil with the exception of S1223 performs better at a higher Re with a typically increased CL and lower CD at each alpha. This is expected because at higher Re, inertial forces dominate and airflow stays attached longer leading to a higher angle of attack at maximum sampled CL and overall more lift. Frequency of laminar separation bubbles decreases in addition to drag decreasing. However S1223 appears to deviate from this trend because much of S1223's data is not reliable. There are a lot of non-converged points at Re = 50k and Re = 100k as noted above which most likely lead to a lot of jagged areas in the lift/drag curves. Additionally, XFOIL exhibits hysteresis which led to a possible different solution branch being used for S1223 Re = 50k curves after alpha = 5°. Theoretically, S1223 should also perform better at higher Re numbers with less drag and more lift at each alpha.

**Method to use to observe non converged points behavior**
1. Checked raw XFOIL polar file for non converged points that did not appear
2. Approached the non converged angle from below using a previous angle who did converge
3. Increased alpha in increments of 0.1° until non converged angle and recorded whether XFOIL converged onto a solution or still did not converge onto a solution.
4. Approached the non converged angle from above using a succeeding angle who did converge
5. Decreased alpha in increments of 0.1° until non converged angle and recorded whether XFOIL converged onto a solution or still did not converge onto a solution.
