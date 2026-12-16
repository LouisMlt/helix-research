# P2 · a new necessary phase test after P count scoring

P showed protection relative to high gemcitabine and rejected a rank reversal. Gross et al. already report high-dose antagonism and early G1 enrichment. Neither that direction nor the combination counts are fresh. **The dual-treatment CYCLE data are still unopened**, including the terminal fractions. Only X9–11 control and single columns have been read. This is a new conditional test of a mechanism on an additional observable in the same wells. It cannot independently validate the P forecasts.

## Can any amount of persistent G1 arrest suffice?

For a blocker A, normalize all cell yields to their own vehicle. Write $x=Y_G/Y_0=2^{-G}$ for gemcitabine's alone response and $R=Y_{AG}/Y_A$ for its effect with blocker. Suppose fraction $z$ of the output under A is fully shielded, retained and still in G1 at readout. The exposed remainder contributes at most $x$ times its A output, with arbitrary terminal phase. Then for $0<x<1$ and $0<R\le1$,

$$
R\le z+(1-z)x,\qquad
F_{AG}\ge z/R\ge L=\max(0,(R-x)/(R(1-x))).
$$

This is sharp with all exposed survivors outside G1 when $R\ge x$. If $R>1$ it already fails by counts. Test the more permissive version in which retained shielded output may be smaller than its original mass, with the same bound. At least $(L-F_{AG})_+$ of final output must then violate strict G1 retention or the common exposed-response ceiling. Allow $x$ to rise to quantify the alternative. Compare also to the weaker $1-x/R$ bound. This is a constraint on response-weighted output, not on the proportion of initial cells ever entering S.

## Design

Use P median windows at 96 h. Primary 100 nM lapatinib and 50 nM palbociclib plus 17 or 30 nM gemcitabine. Same missing AU009 D1 excluded even if CYCLE is present. Secondary 72 h and low gemcitabine. Forecast upper/lower restrictions and numerical alternative benchmarks before seeing any combination fraction. Compare (i) the minimal retained-G1 prediction, (ii) shielded excess plus exposed residual at the single-gemcitabine G1 fraction, (iii) unchanged A or G composition, (iv) multiplicative phase odds relative to vehicle, and (v) halfway change from blocker to gemcitabine in log odds. Report MAE per well and run, no model selection by calibration. The lower bound is primarily an inequality. Treat >10 percentage points below it as a substantial incompatibility (one in ten output cells), with same sign in at least two runs of a dose pair. Test ±0.1 log2 per yield ratio $R,x$ and 5 pp upward G1 allowance jointly, alternative common plate-1 reference, and final-frame instead of window estimates. These are deterministic stress tests. Also report total non-G1 output relative to gemcitabine alone. A lagged cell cycle, loss of a visible G1 marker, off-target effects or altered drug action can each break the model. The alternative of uniform attenuation makes no unique phase prediction.

Separate exploratory test on already observed P counts. For an arbitrary static distribution of fractional access $U\in[0,1]$ giving $R=E[x^U]$, derive compatibility of the observed occupancy proxy for $E[U]$ and constraints across doses, including G1 blockers versus doxorubicin. Sensitivity to vehicle, exclusions and unknown access is required. No claim that occupancy equals access.
