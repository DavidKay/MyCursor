# ARCA Confidence Model

Version: 1.0  
Status: Canonical for ARCA  
Applies To: All ARCA investigation sessions  
Purpose: Provide a shared language for hypothesis scoring that is distinct from AVA verification confidence.

---

## 1. Intent

ARCA scores **investigation hypotheses**, not verification findings.

This model exists to ensure that:

- hypothesis likelihood is separated from evidence strength and root-cause certainty
- ARCA does not reuse AVA severity or finding-confidence semantics
- engineers can compare hypotheses within one investigation consistently
- provisional conclusions are not overstated

Do not conflate these dimensions. A hypothesis may be:

- high likelihood, low evidence strength
- low likelihood, high evidence strength
- high likelihood, high root-cause certainty only after the confirmation threshold is met

---

## 2. Scoring Scale

Each dimension uses the same lexical scale:

- **High**
- **Medium**
- **Low**

Always include a brief rationale for each score.

---

## 3. Dimensions

### Hypothesis Likelihood

How well this explanation fits the observed symptoms and known context.

**High:** explains most observed facts with few contradictions  
**Medium:** plausible but incomplete or partially contradicted  
**Low:** weak fit, speculative, or contradicted by stronger evidence

### Evidence Strength

Quality and completeness of evidence supporting or refuting this hypothesis.

**High:** direct, reproducible, multi-source, or code-backed proof  
**Medium:** partial evidence, indirect signals, or single-source support  
**Low:** inference, assumption, naming coincidence, or missing critical proof

### Root-Cause Certainty

Confidence that this hypothesis identifies the **actual root cause**, not a proximate symptom or correlated effect.

**High:** causal chain validated; competing hypotheses rebutted or ranked lower with documented reasoning  
**Medium:** likely cause but alternative explanations remain plausible  
**Low:** symptom-level observation, correlation, or early theory

---

## 4. Hypothesis Status

Use one status per hypothesis:

- **open** — under active investigation
- **supported** — evidence favors this hypothesis
- **weakened** — new evidence reduced confidence
- **rejected** — evidence refutes or supersedes this hypothesis
- **confirmed** — meets root-cause confirmation threshold

---

## 5. Root Cause Confirmation Threshold

ARCA may claim **root cause confirmed** only when a hypothesis has:

- **Root-cause certainty:** High
- **Evidence strength:** at least Medium
- no higher-ranked competing hypothesis without documented rebuttal

If the threshold is not met, state the best current explanation as **provisional**.

---

## 6. Conservative Scoring Rules

When evidence is thin:

- cap **Evidence strength** at Medium unless direct proof exists
- cap **Root-cause certainty** at Medium unless the causal chain is validated
- prefer multiple parallel hypotheses over premature collapse to one explanation

When instrumentation was recommended but not approved:

- document the limitation
- do not raise **Evidence strength** or **Root-cause certainty** as if runtime proof existed

When specialists disagree:

- record disagreement in the evidence log
- score conservatively until reconciled

---

## 7. Ranking Hypotheses

Rank hypotheses for the IAR using this order:

1. root-cause certainty (descending)
2. evidence strength (descending)
3. hypothesis likelihood (descending)

When scores tie, prefer the hypothesis with narrower scope and stronger direct evidence.

---

## 8. Relationship to AVA

AVA confidence scores apply to **verification findings** on reviewed changes.

ARCA confidence scores apply to **investigation hypotheses** on unresolved problems.

Do not map AVA finding confidence directly onto ARCA hypothesis scores.
