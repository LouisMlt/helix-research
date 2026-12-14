# Can residual RhoA be enough?

Exploratory deduction after [round one](post-test.md). For paclitaxel in HT1080 let $w,k$ be the 14 baseline- and vehicle-corrected pooled WT and GEF-H1 KO RhoA2G means at 4–30 min in Meiring et al. [Fig. 1a,c](https://doi.org/10.1038/s41556-026-02079-4). They are all positive. For $q=\min_i k_i/w_i=0.35448$ and any common coordinatewise increasing, concave map $F$ of these means with $F(0)=0$,

$$
F(k)\ge F(qw)\ge qF(w).
$$

This includes every common nonnegative time filter followed by a saturating concave law or acting on a concave signal. For two independently normalized positive averages followed by a shared concave scalar response, replace $q$ by $\min k/\max w=0.33739$. Filters alone cannot explain the contrast. The log F-actin ratio of responses in Fig. 2c,d is 0.060 centrally. Even dividing the largest KO log response by the smallest WT gives $B=0.11064$. The linear excess gives 0.08955. These are envelopes of experimental averages, with no sampling coverage assigned. They challenge a law on pooled summaries. Single-cell nonlinearities before pooling can violate it.

* If the only change is multiplicative output gain, $g_K/g_W\le B/q=0.3122$ (rounded up). With independent 20% changes in every corrected input, the bound is 0.469. Reconciliation by input errors alone needs at least $(q-B)/(q+B)=52.4\%$ uniform fractional allowance, or at least $\min_i(k_i-Bw_i)/(1+B)=0.01126$ in additive signal units. A common allowance of 0.08214 on each log response could remove the contradiction at the extreme pair.
* For a positive integral followed by the concavity, admit nonnegative unobserved inputs. If fraction $f$ of the integrated WT drive lies inside the measured window, KO drive is at least $qf$ times total WT. Thus at least 68.8% of WT drive would have to be elsewhere. This concerns signal-weighted contributions, not elapsed time. Negative baseline corrections, inhibition, differential biosensor gain or rapid events at stimulus addition invalidate this argument. At time zero KO is slightly negative. At 2 and 32 minutes the P-only comparison still has ratios above the minimum.
* A common differentiable scalar law after the shared average needs log elasticity at least $\log B/\log q=2.123$ somewhere by the mean value theorem. The bound also applies to the exponent of an activating Hill law. This need not be molecular cooperativity.

## A surviving counterexample and a new test

For $x$ scaled to WT nocodazole, let $Y=M x^n/(H^n+x^n)$ predict log fold from the uniform average. Put $p=x_{WP}$ and $a=Y_{WP}/Y_{WN}$. Matching both WT centers fixes $H^n=p^n(1-a)/(a-p^n)$ and $M=Y_{WN}(1+H^n)$. Matching KO paclitaxel then gives $n=5.1393$. Predicted KO nocodazole is 1.0012-fold, within 0.976–1.057. [Constructed examples](../../results/cx007/hill_examples.tsv) also accommodate both extreme KO paclitaxel readings and the WT discodermolide range. They reuse test values and have three free parameters. No repeat scoring or unique inference of a threshold.

Scale WT Fig. 1e paclitaxel by the ratio of WT 10 µM means, 1.09847, to align the independent dose panel. Its 1 µM trace $\ell$ has $0.20336w_i\le\ell_i\le0.85443k_i$ at every included frame. Provided alignment holds, a shared monotone map must give $A_\ell\le\max A_K=1.05178$. A constant WT gain on any nonnegative time average of these frames predicts $A_\ell\ge(\min A_W)^{0.20336}=1.09723$ on the log scale (1.11758 with linear excess). Even WT concavity alone suffices for the lower bound. This uses the WT high-dose range to ask a new question, independent of the earlier gain fit. No actin measurement at this lower dose is used.

A further common multiplier on the aligned low input between 0.54405 (strictly above) and 1.17037 preserves separation. Pointwise worst-case errors of only ±7.85% across low and KO traces could break their ordering. Confirm the ordering, the positive lower ratio and the two high-dose actin ranges in matched, run-linked measurements before using this discriminator. A result between limits challenges both laws under those assumptions. If the ordering fails the numerical limits no longer travel. The stronger formulation uses the actual simultaneous traces and recalculates both limits without cross-panel alignment. A concentration label alone cannot certify this test.

[Frame summaries](../../results/cx007/traces.tsv) · [bounds](../../results/cx007/filter_bounds.tsv) · [dose ordering](../../results/cx007/dose_bounds.tsv) · [calculation](../../src/cx007_filter.py)
