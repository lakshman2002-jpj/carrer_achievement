# ML Scoring Guide - Faculty Promotion System

## Promotion Paths and Requirements

### 1. Faculty → Assistant Professor
- **Required Experience:** 2 years
- **Required Certifications:** 5 certifications
- **Gap Calculation:** 
  - Experience Gap = max(0, 2 - actual_years)
  - Certification Gap = max(0, 5 - actual_certs)
  - Total Gap = Experience Gap + Certification Gap

### 2. Assistant Professor → Associate Professor
- **Required Experience:** 5 years
- **Required Certifications:** 7 certifications (total)
- **Gap Calculation:**
  - Experience Gap = max(0, 5 - actual_years)
  - Certification Gap = max(0, 7 - actual_certs)
  - Total Gap = Experience Gap + Certification Gap

### 3. Associate Professor → Professor
- **Required Experience:** 10 years
- **Required Certifications:** 10 certifications (total)
- **Gap Calculation:**
  - Experience Gap = max(0, 10 - actual_years)
  - Certification Gap = max(0, 10 - actual_certs)
  - Total Gap = Experience Gap + Certification Gap

---

## ML Model Coefficients

- **b0 (Intercept):** -1.2000
- **b_experience:** 0.6000
- **b_achievements:** 0.5000
- **b_is_assistant:** 0.1000
- **b_is_associate:** 0.2000
- **b_is_professor:** 0.3000

### Thresholds
- **Approve Threshold:** 0.70 (70%)
- **Review Threshold:** 0.40 (40%)
- **Below 0.40:** Reject

### ML Score Calculation
```
z = b0 + (b_experience × years) + (b_achievements × certs) + designation_bonus
probability = logistic(z) = 1 / (1 + exp(-z))
```

---

## Scoring Scenarios

### Scenario 1: Requirements MET ✅

#### Example: Faculty → Assistant Professor
- **Experience:** 3 years (Required: 2) ✅
- **Certifications:** 5 (Required: 5) ✅
- **Gap:** 0 (both requirements met)

**ML Calculation:**
- z = -1.2 + (0.6 × 3) + (0.5 × 5) = -1.2 + 1.8 + 2.5 = 3.1
- Probability = logistic(3.1) ≈ 0.957 (95.7%)

**System Behavior:**
- Eligibility Check: ✅ ELIGIBLE
- ML Decision: **APPROVE** (automatically set when requirements met)
- ML Score: **85-99%** (boosted to minimum 85% when eligible)
- Status: **APPROVE**

---

### Scenario 2: Requirements NOT MET (Close - Near Values) ⚠️

#### Example A: Faculty → Assistant Professor (Close)
- **Experience:** 1.5 years (Required: 2) ❌ (Gap: 0.5)
- **Certifications:** 4 (Required: 5) ❌ (Gap: 1)
- **Total Gap:** 1.5

**ML Calculation:**
- z = -1.2 + (0.6 × 1.5) + (0.5 × 4) = -1.2 + 0.9 + 2.0 = 1.7
- Probability = logistic(1.7) ≈ 0.846 (84.6%)

**System Behavior:**
- Eligibility Check: ❌ NOT ELIGIBLE
- ML Decision: **APPROVE** (probability > 70%)
- ML Score: **84.6%**
- Status: **APPROVE** (but eligibility not met, so may need manual review)

#### Example B: Faculty → Assistant Professor (Very Close)
- **Experience:** 2 years (Required: 2) ✅
- **Certifications:** 4 (Required: 5) ❌ (Gap: 1)
- **Total Gap:** 1

**ML Calculation:**
- z = -1.2 + (0.6 × 2) + (0.5 × 4) = -1.2 + 1.2 + 2.0 = 2.0
- Probability = logistic(2.0) ≈ 0.881 (88.1%)

**System Behavior:**
- Eligibility Check: ❌ NOT ELIGIBLE (missing 1 certification)
- ML Decision: **APPROVE** (probability > 70%)
- ML Score: **88.1%**
- Status: **APPROVE** (but eligibility not met)

#### Example C: Assistant Professor → Associate Professor (Close)
- **Experience:** 4 years (Required: 5) ❌ (Gap: 1)
- **Certifications:** 6 (Required: 7) ❌ (Gap: 1)
- **Total Gap:** 2

**ML Calculation:**
- z = -1.2 + (0.6 × 4) + (0.5 × 6) + (0.1 × 1) = -1.2 + 2.4 + 3.0 + 0.1 = 4.3
- Probability = logistic(4.3) ≈ 0.987 (98.7%)

**System Behavior:**
- Eligibility Check: ❌ NOT ELIGIBLE
- ML Decision: **APPROVE** (probability > 70%)
- ML Score: **98.7%**
- Status: **APPROVE** (but eligibility not met)

---

### Scenario 3: Requirements NOT MET (Moderate Gap) ⚠️

#### Example A: Faculty → Assistant Professor
- **Experience:** 1 year (Required: 2) ❌ (Gap: 1)
- **Certifications:** 3 (Required: 5) ❌ (Gap: 2)
- **Total Gap:** 3

**ML Calculation:**
- z = -1.2 + (0.6 × 1) + (0.5 × 3) = -1.2 + 0.6 + 1.5 = 0.9
- Probability = logistic(0.9) ≈ 0.711 (71.1%)

**System Behavior:**
- Eligibility Check: ❌ NOT ELIGIBLE
- ML Decision: **APPROVE** (probability > 70%)
- ML Score: **71.1%**
- Status: **APPROVE** (but eligibility not met)

#### Example B: Assistant Professor → Associate Professor
- **Experience:** 3 years (Required: 5) ❌ (Gap: 2)
- **Certifications:** 5 (Required: 7) ❌ (Gap: 2)
- **Total Gap:** 4

**ML Calculation:**
- z = -1.2 + (0.6 × 3) + (0.5 × 5) + (0.1 × 1) = -1.2 + 1.8 + 2.5 + 0.1 = 3.2
- Probability = logistic(3.2) ≈ 0.961 (96.1%)

**System Behavior:**
- Eligibility Check: ❌ NOT ELIGIBLE
- ML Decision: **APPROVE** (probability > 70%)
- ML Score: **96.1%**
- Status: **APPROVE** (but eligibility not met)

---

### Scenario 4: Requirements NOT MET (Large Gap) ❌

#### Example A: Faculty → Assistant Professor
- **Experience:** 0.5 years (Required: 2) ❌ (Gap: 1.5)
- **Certifications:** 2 (Required: 5) ❌ (Gap: 3)
- **Total Gap:** 4.5

**ML Calculation:**
- z = -1.2 + (0.6 × 0.5) + (0.5 × 2) = -1.2 + 0.3 + 1.0 = 0.1
- Probability = logistic(0.1) ≈ 0.525 (52.5%)

**System Behavior:**
- Eligibility Check: ❌ NOT ELIGIBLE
- ML Decision: **REVIEW** (40% ≤ probability < 70%)
- ML Score: **52.5%**
- Status: **REVIEW**

#### Example B: Faculty → Assistant Professor
- **Experience:** 0 years (Required: 2) ❌ (Gap: 2)
- **Certifications:** 1 (Required: 5) ❌ (Gap: 4)
- **Total Gap:** 6

**ML Calculation:**
- z = -1.2 + (0.6 × 0) + (0.5 × 1) = -1.2 + 0 + 0.5 = -0.7
- Probability = logistic(-0.7) ≈ 0.332 (33.2%)

**System Behavior:**
- Eligibility Check: ❌ NOT ELIGIBLE
- ML Decision: **REJECT** (probability < 40%)
- ML Score: **33.2%**
- Status: **REJECT**

#### Example C: Assistant Professor → Associate Professor
- **Experience:** 2 years (Required: 5) ❌ (Gap: 3)
- **Certifications:** 3 (Required: 7) ❌ (Gap: 4)
- **Total Gap:** 7

**ML Calculation:**
- z = -1.2 + (0.6 × 2) + (0.5 × 3) + (0.1 × 1) = -1.2 + 1.2 + 1.5 + 0.1 = 1.6
- Probability = logistic(1.6) ≈ 0.832 (83.2%)

**System Behavior:**
- Eligibility Check: ❌ NOT ELIGIBLE
- ML Decision: **APPROVE** (probability > 70%)
- ML Score: **83.2%**
- Status: **APPROVE** (but eligibility not met)

#### Example D: Associate Professor → Professor
- **Experience:** 5 years (Required: 10) ❌ (Gap: 5)
- **Certifications:** 5 (Required: 10) ❌ (Gap: 5)
- **Total Gap:** 10

**ML Calculation:**
- z = -1.2 + (0.6 × 5) + (0.5 × 5) + (0.2 × 1) = -1.2 + 3.0 + 2.5 + 0.2 = 4.5
- Probability = logistic(4.5) ≈ 0.989 (98.9%)

**System Behavior:**
- Eligibility Check: ❌ NOT ELIGIBLE
- ML Decision: **APPROVE** (probability > 70%)
- ML Score: **98.9%**
- Status: **APPROVE** (but eligibility not met)

---

## Display Probability Ranges (UI Display)

The system uses different probability ranges for display based on the decision:

### When Decision = APPROVE
- **Display Range:** 91% - 99%
- **Calculation:** `min(0.99, max(0.91, base_probability))`
- Example: If base probability is 85%, display shows 91-99%

### When Decision = REVIEW or REJECT
The display probability is calculated based on gaps:

#### If Total Gap ≤ 2 (Close to requirements)
- **Display Range:** 60% - 70%
- **Calculation:** `0.60 + (0.10 × scale)`
- Where scale = (2 - min(totalGap, 2)) / 2.0

#### If Total Gap > 2 (Far from requirements)
- **Display Range:** 40% - 50%
- **Calculation:** `max(0.40, 0.50 - (0.10 × scaleDown))`
- Where scaleDown = min((totalGap - 2) / 6.0, 1.0)

---

## Summary Table: Gap Thresholds

| Total Gap | Decision Range | Typical Score | Status |
|-----------|---------------|---------------|--------|
| 0 (Requirements Met) | APPROVE | 85-99% | ✅ Auto-approve |
| 1-2 | APPROVE/REVIEW | 60-99% | ⚠️ May need review |
| 3-4 | APPROVE/REVIEW | 50-99% | ⚠️ Needs review |
| 5-6 | REVIEW | 40-60% | ⚠️ Review required |
| 7+ | REJECT/REVIEW | 30-50% | ❌ Likely reject |

**Note:** The ML model can still show APPROVE even with gaps if the calculated probability exceeds 70%, but the eligibility check will mark it as NOT ELIGIBLE.

---

## Key Points

1. **When Requirements Are Met:** 
   - Status: ✅ APPROVE
   - Score: 85-99% (minimum 85% guaranteed)
   - Eligibility: ELIGIBLE

2. **When Requirements Are Close (Gap ≤ 2):**
   - Status: Usually APPROVE or REVIEW
   - Score: 60-99% (varies based on actual values)
   - Eligibility: NOT ELIGIBLE
   - Display: 60-70%

3. **When Requirements Have Large Gap (Gap > 6):**
   - Status: REVIEW or REJECT
   - Score: 30-60%
   - Eligibility: NOT ELIGIBLE
   - Display: 40-50%

4. **Automatic Approval:** When eligibility requirements are met, the system automatically sets decision to APPROVE with minimum 85% score, regardless of ML calculation.

