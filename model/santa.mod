# P1 | General GMPL model. Run from the project root using the README command.
set I;
param w {I} > 0;
param v {I} > 0;
param n {I}, integer, >= 1, <= 10;
param W >= 0;
param V >= 0;

# Pack child i's gift exactly when x[i] = 1.
var x {I}, binary;

maximize TotalNiceness:
    sum {i in I} n[i] * x[i];

s.t. WeightCapacity:
    sum {i in I} w[i] * x[i] <= W;

s.t. VolumeCapacity:
    sum {i in I} v[i] * x[i] <= V;

solve;

# Replace the previous run's output and include every child in input order.
printf "id,selected\n" > "solution.csv";
printf {i in I} "%s,%d\n", i, x[i] >> "solution.csv";

end;
