#!/usr/bin/env python3
"""Standalone Kalton/Lohr weighted ratio estimator with Taylor-linearized FPC 95% CIs.

Companion code for:
Postoperative Urinary Retention After General Surgery:
A Methodological Systematic Review of Definitions, Thresholds, and Timing
OSF registration: https://osf.io/2xsw5/

Requires Python 3.12+ and NumPy.
"""
from __future__ import annotations

import math, numpy as np

def kalton_lohr_ratio_ci(strata_meta, inc_by_stratum, focused_recs, pred, subpop=None):
    """Exact Kalton/Lohr weighted ratio estimator + Taylor-linearized FPC 95% CI."""
    y_inc = d_inc = 0.0
    units = []
    for h, m in strata_meta.items():
        N_h, n_s, n_abs, n_so, n_ass = m["N_h"], m["n_sampled_h"], m["n_abs_h"], m["n_sought_h"], m["n_assessed_h"]
        w_ass = (N_h / n_s) * (n_so / n_ass)
        w_abs = N_h / n_s
        w_v, d_v, y_v = [], [], []
        inc_list = inc_by_stratum.get(h, [])
        for r in inc_list:
            in_sub = 1.0 if (subpop is None or subpop(r)) else 0.0
            w_v.append(w_ass); d_v.append(in_sub); y_v.append(in_sub if pred(r) else 0.0)
        n_excl = max(0, n_ass - len(inc_list))
        w_v += [w_ass]*n_excl + [w_abs]*n_abs
        d_v += [0.0]*(n_excl + n_abs); y_v += [0.0]*(n_excl + n_abs)
        w, d, y = np.array(w_v), np.array(d_v), np.array(y_v)
        y_inc += float(np.sum(w * y)); d_inc += float(np.sum(w * d))
        units.append((N_h, w, d, y))
    f_sub = [r for r in focused_recs if (subpop is None or subpop(r))]
    f_num = sum(1.0 for r in f_sub if pred(r)); f_den = float(len(f_sub))
    p_inc = y_inc / d_inc if d_inc > 0 else 0.0
    p_comb = (f_num + y_inc) / (f_den + d_inc) if (f_den + d_inc) > 0 else 0.0
    v_inc = v_comb = 0.0
    for N_h, w, d, y in units:
        m_h = len(w)
        if m_h <= 1: continue
        fpc = max(0.0, 1.0 - min(1.0, m_h / N_h))
        if d_inc > 0: v_inc += m_h * fpc * float(np.var(w * (y - p_inc * d) / d_inc, ddof=1))
        if f_den + d_inc > 0: v_comb += m_h * fpc * float(np.var(w * (y - p_comb * d) / (f_den + d_inc), ddof=1))
    se_i, se_c = math.sqrt(max(0.0, v_inc)), math.sqrt(max(0.0, v_comb))
    return (p_inc, max(0.0, p_inc - 1.96*se_i), min(1.0, p_inc + 1.96*se_i)), (p_comb, max(0.0, p_comb - 1.96*se_c), min(1.0, p_comb + 1.96*se_c))
