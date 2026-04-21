import pandas as pd
import numpy as np
from sklearn.metrics import cohen_kappa_score

pd.set_option('display.max_columns', 20)
pd.set_option('display.width', 120)


# ═══════════════════════════════════════════════════════════════════
# 0. LOAD DATA
# ═══════════════════════════════════════════════════════════════════
gpt4o    = pd.read_csv('autoqa_output_gpt4o_240.csv')
gpt51    = pd.read_csv('autoqa_output_gpt51_240.csv')
outcomes = pd.read_csv('outcomes_240.csv')

# Merge outcomes onto each model's frame
df4o = gpt4o.merge(outcomes, on='record_id')
df51 = gpt51.merge(outcomes, on='record_id')

items = [f'item_{i}_answer' for i in range(1, 17)]

print(f"Loaded: {len(gpt4o)} lessons | {len(outcomes)} outcomes records")
print(f"Base rate next_lesson_attended : {outcomes['next_lesson_attended'].mean():.3f}")
print(f"Base rate m1_retained          : {outcomes['m1_retained'].mean():.3f}\n")


# ═══════════════════════════════════════════════════════════════════
# BLOCK 1 — RELIABILITY
# ═══════════════════════════════════════════════════════════════════

print("=" * 68)
print("BLOCK 1 — RELIABILITY: Agreement & Cohen's κ (all 16 items)")
print("=" * 68)
print(f"\n{'Item':<8} {'μ 4o':>6} {'μ 51':>6} {'Δμ':>6} {'Agree%':>8} {'Kappa':>8}  Landis & Koch")
print("-" * 68)

reliability = []
for col in items:
    a = gpt4o[col].fillna(0).astype(int)
    b = gpt51[col].fillna(0).astype(int)
    agree = (a == b).mean()
    try:
        kappa = cohen_kappa_score(a, b)
    except Exception:
        kappa = float('nan')

    if   kappa >= 0.81: interp = "Almost perfect ✅"
    elif kappa >= 0.61: interp = "Substantial    ✅"
    elif kappa >= 0.41: interp = "Moderate       ⚠️"
    elif kappa >= 0.21: interp = "Fair           ⚠️"
    elif kappa >= 0.0:  interp = "Slight         ❌"
    else:               interp = "Poor           ❌"

    reliability.append({
        'item'           : col.replace('_answer', ''),
        'mean_4o'        : a.mean(),
        'mean_51'        : b.mean(),
        'delta_mean'     : b.mean() - a.mean(),
        'agreement'      : agree,
        'kappa'          : kappa,
        'interpretation' : interp,
    })
    print(f"{col.replace('_answer',''):<8} {a.mean():>6.3f} {b.mean():>6.3f} "
          f"{b.mean()-a.mean():>+6.3f} {agree:>8.3f} {kappa:>8.3f}  {interp}")

rel_df = pd.DataFrame(reliability)


print("=" * 68)
print("TASK 3 — REWRITTEN RUBRIC ITEMS")
print("=" * 68)



# ═══════════════════════════════════════════════════════════════════
# BLOCK 2 — PREDICTIVE USEFULNESS
# ═══════════════════════════════════════════════════════════════════

print("=" * 68)
print("BLOCK 2 — PREDICTIVE USEFULNESS")
print("=" * 68)

print(f"\nBase rates: NLA = {outcomes['next_lesson_attended'].mean():.3f}  "
      f"M1 = {outcomes['m1_retained'].mean():.3f}\n")

print(f"{'Item':<8} {'Kappa':>7} {'4o→NLA':>8} {'4o→M1':>8} {'51→NLA':>8} {'51→M1':>8}  Consistent?")
print("-" * 72)

predictive = []
for col in items:
    a  = df4o[col].fillna(0).astype(int)
    b  = df51[col].fillna(0).astype(int)
    ka = gpt4o[col].fillna(0).astype(int)
    kb = gpt51[col].fillna(0).astype(int)

    nla4 = a.corr(df4o['next_lesson_attended'])
    m14  = a.corr(df4o['m1_retained'])
    nla5 = b.corr(df51['next_lesson_attended'])
    m15  = b.corr(df51['m1_retained'])

    try:
        kappa = cohen_kappa_score(ka, kb)
    except Exception:
        kappa = float('nan')

    # Consistent = both models agree on sign of correlation
    sign4 = np.sign(nla4) if not np.isnan(nla4) else 0
    sign5 = np.sign(nla5) if not np.isnan(nla5) else 0
    consistent = "✓" if sign4 == sign5 and sign4 != 0 else "✗"

    predictive.append({
        'item'       : col.replace('_answer', ''),
        'kappa'      : kappa,
        'cor_4o_nla' : nla4,
        'cor_4o_m1'  : m14,
        'cor_51_nla' : nla5,
        'cor_51_m1'  : m15,
        'consistent' : consistent,
    })
    print(f"{col.replace('_answer',''):<8} {kappa:>7.3f} {nla4:>8.3f} {m14:>8.3f} "
          f"{nla5:>8.3f} {m15:>8.3f}  {consistent}")

pred_df = pd.DataFrame(predictive)

# ── TOP SIGNALS ──────────────────────────────────────────────────
print("\n=== TOP SIGNALS: κ ≥ 0.40 AND consistent direction across models ===\n")
top = (pred_df[(pred_df['kappa'] >= 0.4) & (pred_df['consistent'] == '✓')]
       .sort_values('cor_4o_nla', ascending=False))
print(top[['item', 'kappa', 'cor_4o_nla', 'cor_4o_m1', 'cor_51_nla', 'cor_51_m1']].to_string(index=False))


print("\n" + "=" * 68)
print("TASK 4 — DEEP DIVE: MOST PROMISING SIGNALS")
print("=" * 68)

for item_n, label in [(3, "Revision of Previous Class"), (14, "Student-led Wrap-Up")]:
    col = f'item_{item_n}_answer'
    a   = df4o[col].fillna(0).astype(int)
    b   = df51[col].fillna(0).astype(int)
    kappa = cohen_kappa_score(
        gpt4o[col].fillna(0).astype(int),
        gpt51[col].fillna(0).astype(int)
    )

    print(f"\n--- item_{item_n}: {label} (κ = {kappa:.3f}) ---")
    print(f"{'Score':<7} {'n':>5} {'NLA (4o)':>10} {'M1 (4o)':>10}  Lift vs base")
    for val in [0, 1]:
        mask = a == val
        nla  = df4o.loc[mask, 'next_lesson_attended'].mean()
        m1   = df4o.loc[mask, 'm1_retained'].mean()
        n    = mask.sum()
        nla_base = outcomes['next_lesson_attended'].mean()
        m1_base  = outcomes['m1_retained'].mean()
        lift_nla = nla - nla_base
        lift_m1  = m1 - m1_base
        print(f"  {val}     {n:>5}  {nla:>10.3f}  {m1:>10.3f}  "
              f"NLA {lift_nla:+.3f}  M1 {lift_m1:+.3f}")
