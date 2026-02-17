# Quick Reference: AI Scores & Status by Scenario

## 1. Scores and Status When Requirements ARE MET ✅

### Faculty → Assistant Professor
- **Example:** 3 years experience + 5 certifications (Required: 2 years + 5 certs)
- **Gap:** 0 (both requirements exceeded/met)
- **Eligibility:** ✅ ELIGIBLE
- **AI Decision:** **APPROVE**
- **AI Score:** **85-99%** (minimum 85% guaranteed)
- **Status Display:** Green/Approved

### Assistant Professor → Associate Professor
- **Example:** 6 years experience + 8 certifications (Required: 5 years + 7 certs)
- **Gap:** 0
- **Eligibility:** ✅ ELIGIBLE
- **AI Decision:** **APPROVE**
- **AI Score:** **85-99%**
- **Status Display:** Green/Approved

### Associate Professor → Professor
- **Example:** 12 years experience + 12 certifications (Required: 10 years + 10 certs)
- **Gap:** 0
- **Eligibility:** ✅ ELIGIBLE
- **AI Decision:** **APPROVE**
- **AI Score:** **85-99%**
- **Status Display:** Green/Approved

---

## 2. Scores and Status When Requirements NOT MET (Near Values) ⚠️

### Faculty → Assistant Professor (Close Cases)

#### Case A: Missing 1 certification
- **Example:** 2 years experience + 4 certifications (Required: 2 years + 5 certs)
- **Gap:** 1 (missing 1 cert)
- **Eligibility:** ❌ NOT ELIGIBLE
- **AI Decision:** **APPROVE** (ML score > 70%)
- **AI Score:** **88%**
- **Display Score:** **60-70%**
- **Status:** Yellow/Review (despite AI approval)

#### Case B: Missing 0.5 years experience
- **Example:** 1.5 years experience + 5 certifications (Required: 2 years + 5 certs)
- **Gap:** 0.5 (missing 0.5 years)
- **Eligibility:** ❌ NOT ELIGIBLE
- **AI Decision:** **APPROVE** (ML score > 70%)
- **AI Score:** **85%**
- **Display Score:** **60-70%**
- **Status:** Yellow/Review

#### Case C: Missing both slightly
- **Example:** 1.5 years experience + 4 certifications (Required: 2 years + 5 certs)
- **Gap:** 1.5 (missing 0.5 years + 1 cert)
- **Eligibility:** ❌ NOT ELIGIBLE
- **AI Decision:** **APPROVE** (ML score > 70%)
- **AI Score:** **85%**
- **Display Score:** **60-70%**
- **Status:** Yellow/Review

### Assistant Professor → Associate Professor (Close Cases)

#### Case A: Missing 1 certification
- **Example:** 5 years experience + 6 certifications (Required: 5 years + 7 certs)
- **Gap:** 1
- **Eligibility:** ❌ NOT ELIGIBLE
- **AI Decision:** **APPROVE**
- **AI Score:** **99%**
- **Display Score:** **60-70%**
- **Status:** Yellow/Review

#### Case B: Missing 1 year experience
- **Example:** 4 years experience + 7 certifications (Required: 5 years + 7 certs)
- **Gap:** 1
- **Eligibility:** ❌ NOT ELIGIBLE
- **AI Decision:** **APPROVE**
- **AI Score:** **99%**
- **Display Score:** **60-70%**
- **Status:** Yellow/Review

---

## 3. Scores and Status When Requirements NOT MET (Good Gap) ❌

### Faculty → Assistant Professor (Large Gap)

#### Case A: Moderate Gap
- **Example:** 1 year experience + 3 certifications (Required: 2 years + 5 certs)
- **Gap:** 3 (missing 1 year + 2 certs)
- **Eligibility:** ❌ NOT ELIGIBLE
- **AI Decision:** **REVIEW** (ML score 40-70%)
- **AI Score:** **52%**
- **Display Score:** **40-50%**
- **Status:** Yellow/Review

#### Case B: Large Gap
- **Example:** 0.5 years experience + 2 certifications (Required: 2 years + 5 certs)
- **Gap:** 4.5 (missing 1.5 years + 3 certs)
- **Eligibility:** ❌ NOT ELIGIBLE
- **AI Decision:** **REVIEW**
- **AI Score:** **52%**
- **Display Score:** **40-50%**
- **Status:** Yellow/Review

#### Case C: Very Large Gap
- **Example:** 0 years experience + 1 certification (Required: 2 years + 5 certs)
- **Gap:** 6 (missing 2 years + 4 certs)
- **Eligibility:** ❌ NOT ELIGIBLE
- **AI Decision:** **REJECT** (ML score < 40%)
- **AI Score:** **33%**
- **Display Score:** **40-50%**
- **Status:** Red/Reject

### Assistant Professor → Associate Professor (Large Gap)

#### Case A: Moderate Gap
- **Example:** 2 years experience + 3 certifications (Required: 5 years + 7 certs)
- **Gap:** 7 (missing 3 years + 4 certs)
- **Eligibility:** ❌ NOT ELIGIBLE
- **AI Decision:** **APPROVE** (designation bonus helps)
- **AI Score:** **70%**
- **Display Score:** **40-50%**
- **Status:** Yellow/Review

---

## 2. Gap Requirements by Role Transition

### Faculty → Assistant Professor
| Requirement | Value | Gap Calculation |
|------------|-------|----------------|
| Experience | 2 years | `max(0, 2 - actual_years)` |
| Certifications | 5 certs | `max(0, 5 - actual_certs)` |
| **Total Gap** | **Sum of both** | `exp_gap + cert_gap` |

**Example Gaps:**
- 3 years + 5 certs → Gap = 0 ✅
- 2 years + 4 certs → Gap = 1 ⚠️
- 1 year + 3 certs → Gap = 3 ❌
- 0 years + 1 cert → Gap = 6 ❌

---

### Assistant Professor → Associate Professor
| Requirement | Value | Gap Calculation |
|------------|-------|----------------|
| Experience | 5 years | `max(0, 5 - actual_years)` |
| Certifications | 7 certs | `max(0, 7 - actual_certs)` |
| **Total Gap** | **Sum of both** | `exp_gap + cert_gap` |

**Example Gaps:**
- 6 years + 8 certs → Gap = 0 ✅
- 5 years + 6 certs → Gap = 1 ⚠️
- 4 years + 5 certs → Gap = 3 ❌
- 2 years + 3 certs → Gap = 7 ❌

---

### Associate Professor → Professor
| Requirement | Value | Gap Calculation |
|------------|-------|----------------|
| Experience | 10 years | `max(0, 10 - actual_years)` |
| Certifications | 10 certs | `max(0, 10 - actual_certs)` |
| **Total Gap** | **Sum of both** | `exp_gap + cert_gap` |

**Example Gaps:**
- 12 years + 12 certs → Gap = 0 ✅
- 10 years + 9 certs → Gap = 1 ⚠️
- 8 years + 7 certs → Gap = 5 ❌
- 5 years + 5 certs → Gap = 10 ❌

---

## Gap Interpretation Summary

| Total Gap | Status | AI Decision | AI Score Range | Display Score |
|-----------|--------|-------------|----------------|---------------|
| **0** | ✅ ELIGIBLE | APPROVE | 85-99% | 91-99% |
| **1-2** | ❌ NOT ELIGIBLE | APPROVE/REVIEW | 60-99% | 60-70% |
| **3-4** | ❌ NOT ELIGIBLE | APPROVE/REVIEW | 50-99% | 50-60% |
| **5-6** | ❌ NOT ELIGIBLE | REVIEW | 40-70% | 40-50% |
| **7+** | ❌ NOT ELIGIBLE | REVIEW/REJECT | 30-70% | 40-50% |

---

## Key Points

1. **When Requirements Met (Gap = 0):**
   - Always APPROVE with 85-99% score
   - Green status, automatic approval

2. **When Close (Gap 1-2):**
   - Usually APPROVE but NOT ELIGIBLE
   - Display shows 60-70% (lower than actual)
   - Yellow status, needs review

3. **When Moderate Gap (Gap 3-6):**
   - REVIEW or APPROVE depending on ML calculation
   - Display shows 40-60%
   - Yellow status

4. **When Large Gap (Gap 7+):**
   - REVIEW or REJECT
   - Display shows 40-50%
   - Red/Yellow status

