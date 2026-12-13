"""Finite counterexample to identification. All values are hypothetical."""
from fractions import Fraction as F
from itertools import product

from .cx005 import write, OUT


def response(model, intact, corrected):
    """Fixed established resistant target and sustained inhibition."""
    unbuffered = 1 - intact
    abnormal_output = 1 - corrected
    if model == 'A':
        harmful_state = unbuffered * abnormal_output
    elif model == 'B':
        harmful_state = unbuffered
    else:
        raise ValueError(model)
    error = F(1,10) + F(1,5)*harmful_state
    outgrowth = 8 - 20*(error-F(1,10))
    # Arbitrary taxane response score, higher means more sensitivity.
    return outgrowth, error, intact


def effects(model):
    def gain(s, k):
        return response(model, s, 1)[k] - response(model, s, 0)[k]
    return tuple((gain(0,k), gain(0,k)-gain(1,k)) for k in (0,1))


def main():
    OUT.mkdir(exist_ok=True,parents=True)
    rows = []
    for model,s,m in product('AB', (0,1), (0,1)):
        y,e,pac = response(model,s,m)
        rows.append(dict(status='synthetic_proof_only', model=model, STMN2_intact=s,
                         MATCAP='normalized' if m else 'native', Y=float(y),
                         error_risk=float(e), separate_taxane_score=pac))
    write('synthetic_countermodels',rows)


if __name__ == '__main__':
    main()
