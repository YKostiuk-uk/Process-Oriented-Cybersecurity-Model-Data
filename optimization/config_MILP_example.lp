\ Example MILP formulation for resource allocation
\ Minimize risk subject to budget constraints

minimize
  obj: 0.4 r_BP1 + 0.35 r_BP2 + 0.25 r_BP3

subject to
  budget: 2 x1 + 3 x2 + 1 x3 <= 10
  rel_BP1: r_BP1 >= 0.9 - 0.1 x1
  rel_BP2: r_BP2 >= 0.9 - 0.1 x2
  rel_BP3: r_BP3 >= 0.9 - 0.1 x3

bounds
  0 <= x1 <= 1
  0 <= x2 <= 1
  0 <= x3 <= 1

generals
  x1 x2 x3

end
