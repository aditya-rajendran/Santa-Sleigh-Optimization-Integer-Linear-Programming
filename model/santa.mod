# P1 | General GMPL model. Run from the project root using the README command.
set I;
param w {I} > 0;
param v {I} > 0;
param n {I}, integer, >= 1, <= 10;
param W >= 0;
param V >= 0;

# TODO P1 | Declare binary x indexed by I. One means packed.
# TODO P1 | Maximize TotalNiceness.
# TODO P1 | Add WeightCapacity and VolumeCapacity using W and V.
# TODO P1 | Add solve; then write solution.csv in the working directory.
# Overwrite the header id,selected and append one row per ID, including zeros.
# See data/expected.csv for the exact layout. Never hardcode the answers.
end;
