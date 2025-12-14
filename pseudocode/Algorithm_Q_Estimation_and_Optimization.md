# Algorithm: Q_Estimation_and_Optimization

**Input:**
- attack stream λ(t)
- business process parameters P_b
- weights w_i
- local security metrics r_i
- available security budget S_a

**Output:**
- updated integral security index Q

1. Generate Poisson event streams for each scenario S1–S6.
2. For each business process BP_k:
     2.1. Aggregate local events into risk metrics r_i.
     2.2. Compute local security index R_k.
3. Compute integral index Q using power-based aggregation of R_k with weights w_i.
4. If optimization is enabled:
     4.1. Solve MILP to obtain optimal allocation x*.
     4.2. Update local metrics r_i based on x* and recompute R_k.
     4.3. Recompute Q.
5. Return Q.
