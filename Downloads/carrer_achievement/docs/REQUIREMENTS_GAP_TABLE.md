# Promotion Requirements & Gap Analysis

## Complete Requirements Table

| From Designation | To Designation | Required Experience | Required Certifications | Experience Gap Formula | Certification Gap Formula |
|-----------------|----------------|-------------------|----------------------|---------------------|------------------------|
| Faculty | Assistant Professor | 2 years | 5 certifications | `max(0, 2 - actual_years)` | `max(0, 5 - actual_certs)` |
| Assistant Professor | Associate Professor | 5 years | 7 certifications | `max(0, 5 - actual_years)` | `max(0, 7 - actual_certs)` |
| Associate Professor | Professor | 10 years | 10 certifications | `max(0, 10 - actual_years)` | `max(0, 10 - actual_certs)` |

---

## Gap Scenarios by Promotion Path

### 1. Faculty → Assistant Professor

#### Requirements: 2 years experience + 5 certifications

| Experience | Certifications | Exp Gap | Cert Gap | Total Gap | Eligibility | Typical ML Score | Decision |
|-----------|---------------|---------|----------|-----------|-------------|-----------------|----------|
| 3 years | 5 certs | 0 | 0 | 0 | ✅ ELIGIBLE | 85-99% | APPROVE |
| 2 years | 5 certs | 0 | 0 | 0 | ✅ ELIGIBLE | 85-99% | APPROVE |
| 2 years | 4 certs | 0 | 1 | 1 | ❌ NOT ELIGIBLE | 88% | APPROVE |
| 1.5 years | 5 certs | 0.5 | 0 | 0.5 | ❌ NOT ELIGIBLE | 85% | APPROVE |
| 1.5 years | 4 certs | 0.5 | 1 | 1.5 | ❌ NOT ELIGIBLE | 85% | APPROVE |
| 1 year | 4 certs | 1 | 1 | 2 | ❌ NOT ELIGIBLE | 71% | APPROVE |
| 1 year | 3 certs | 1 | 2 | 3 | ❌ NOT ELIGIBLE | 52% | REVIEW |
| 0.5 years | 2 certs | 1.5 | 3 | 4.5 | ❌ NOT ELIGIBLE | 52% | REVIEW |
| 0 years | 1 cert | 2 | 4 | 6 | ❌ NOT ELIGIBLE | 33% | REJECT |

---

### 2. Assistant Professor → Associate Professor

#### Requirements: 5 years experience + 7 certifications

| Experience | Certifications | Exp Gap | Cert Gap | Total Gap | Eligibility | Typical ML Score | Decision |
|-----------|---------------|---------|----------|-----------|-------------|-----------------|----------|
| 6 years | 8 certs | 0 | 0 | 0 | ✅ ELIGIBLE | 85-99% | APPROVE |
| 5 years | 7 certs | 0 | 0 | 0 | ✅ ELIGIBLE | 85-99% | APPROVE |
| 5 years | 6 certs | 0 | 1 | 1 | ❌ NOT ELIGIBLE | 99% | APPROVE |
| 4 years | 7 certs | 1 | 0 | 1 | ❌ NOT ELIGIBLE | 99% | APPROVE |
| 4 years | 6 certs | 1 | 1 | 2 | ❌ NOT ELIGIBLE | 99% | APPROVE |
| 3 years | 6 certs | 2 | 1 | 3 | ❌ NOT ELIGIBLE | 96% | APPROVE |
| 3 years | 5 certs | 2 | 2 | 4 | ❌ NOT ELIGIBLE | 96% | APPROVE |
| 2 years | 5 certs | 3 | 2 | 5 | ❌ NOT ELIGIBLE | 83% | APPROVE |
| 2 years | 3 certs | 3 | 4 | 7 | ❌ NOT ELIGIBLE | 70% | APPROVE |
| 1 year | 3 certs | 4 | 4 | 8 | ❌ NOT ELIGIBLE | 50% | REVIEW |

---

### 3. Associate Professor → Professor

#### Requirements: 10 years experience + 10 certifications

| Experience | Certifications | Exp Gap | Cert Gap | Total Gap | Eligibility | Typical ML Score | Decision |
|-----------|---------------|---------|----------|-----------|-------------|-----------------|----------|
| 12 years | 12 certs | 0 | 0 | 0 | ✅ ELIGIBLE | 85-99% | APPROVE |
| 10 years | 10 certs | 0 | 0 | 0 | ✅ ELIGIBLE | 85-99% | APPROVE |
| 10 years | 9 certs | 0 | 1 | 1 | ❌ NOT ELIGIBLE | 99% | APPROVE |
| 9 years | 10 certs | 1 | 0 | 1 | ❌ NOT ELIGIBLE | 99% | APPROVE |
| 8 years | 9 certs | 2 | 1 | 3 | ❌ NOT ELIGIBLE | 99% | APPROVE |
| 7 years | 8 certs | 3 | 2 | 5 | ❌ NOT ELIGIBLE | 99% | APPROVE |
| 5 years | 7 certs | 5 | 3 | 8 | ❌ NOT ELIGIBLE | 99% | APPROVE |
| 5 years | 5 certs | 5 | 5 | 10 | ❌ NOT ELIGIBLE | 99% | APPROVE |
| 3 years | 4 certs | 7 | 6 | 13 | ❌ NOT ELIGIBLE | 95% | APPROVE |
| 2 years | 3 certs | 8 | 7 | 15 | ❌ NOT ELIGIBLE | 85% | APPROVE |

**Note:** For Associate → Professor, the designation bonus (0.2) helps boost scores significantly, so even with large gaps, the ML score often exceeds 70%.

---

## Gap Interpretation Guide

### Total Gap = 0 (Requirements Met)
- **Status:** ✅ ELIGIBLE
- **AI Decision:** APPROVE
- **AI Score:** 85-99%
- **Action:** Automatic approval

### Total Gap = 1-2 (Close to Requirements)
- **Status:** ❌ NOT ELIGIBLE
- **AI Decision:** Usually APPROVE (if ML score > 70%)
- **AI Score:** 60-99%
- **Display Score:** 60-70%
- **Action:** May need manual review despite AI approval

### Total Gap = 3-4 (Moderate Gap)
- **Status:** ❌ NOT ELIGIBLE
- **AI Decision:** APPROVE or REVIEW (depends on ML calculation)
- **AI Score:** 50-99%
- **Display Score:** 50-60%
- **Action:** Requires review

### Total Gap = 5-6 (Significant Gap)
- **Status:** ❌ NOT ELIGIBLE
- **AI Decision:** REVIEW or APPROVE (if designation bonus helps)
- **AI Score:** 40-85%
- **Display Score:** 40-50%
- **Action:** Needs thorough review

### Total Gap = 7+ (Large Gap)
- **Status:** ❌ NOT ELIGIBLE
- **AI Decision:** REVIEW or REJECT
- **AI Score:** 30-70%
- **Display Score:** 40-50%
- **Action:** Likely rejection, but may review

---

## Key Formulas

### Gap Calculation
```php
$expGap = max(0, $required_experience - $actual_experience);
$certGap = max(0, $required_certifications - $actual_certifications);
$totalGap = $expGap + $certGap;
```

### ML Score Calculation
```php
$z = -1.2 
    + (0.6 × experience_years)
    + (0.5 × certifications)
    + (0.1 × is_assistant)  // if current is Assistant Professor
    + (0.2 × is_associate)  // if current is Associate Professor
    + (0.3 × is_professor); // if current is Professor

$probability = 1 / (1 + exp(-$z));
```

### Decision Logic
```php
if (eligibility_met) {
    decision = 'approve';
    probability = max(calculated_prob, 0.85); // Minimum 85%
} else {
    if (probability >= 0.70) decision = 'approve';
    elseif (probability >= 0.40) decision = 'review';
    else decision = 'reject';
}
```

---

## Display Probability Calculation

### For APPROVE Decision
```php
display_probability = min(0.99, max(0.91, base_probability));
```

### For REVIEW/REJECT Decision
```php
if (totalGap <= 2) {
    scale = (2 - min(totalGap, 2)) / 2.0;
    display_probability = 0.60 + (0.10 × scale); // 60-70%
} else {
    excess = totalGap - 2;
    scaleDown = min(excess / 6.0, 1.0);
    display_probability = max(0.40, 0.50 - (0.10 × scaleDown)); // 40-50%
}
```

