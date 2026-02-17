# ML Integration Plan

Goal: Augment the rule-based eligibility with a predictive service that estimates promotion approval likelihood and provides reason codes.

## Architecture
- Service: Python FastAPI microservice (`ml-service`) running separately.
- Model: Start with Logistic Regression or Gradient Boosting; switch to more complex models later.
- Storage: Persist training data and predictions for audit in the app DB.

## Data & Features
Training labels: historical `promotion_applications.status` (Approved=1, Rejected=0).

Candidate features (extendable):
- `experience_years` (computed from `join_date` or profile)
- `achievements_count` (from `achievements`)
- `publications_count`, `citations`, `grants_amount` (add via future tables)
- `teaching_score`, `service_hours` (future tables)
- `current_designation`, `target_designation`, `department`
- `time_in_current_role`

## API Design
`POST /predict`
Request:
```
{
  "faculty_id": 123,
  "current_designation": "Assistant Professor",
  "target_designation": "Associate Professor",
  "experience_years": 6,
  "achievements_count": 8,
  "department": "Computer Science"
}
```
Response:
```
{
  "eligible_rule": true,
  "approval_probability": 0.82,
  "threshold": 0.7,
  "decision": "approve",
  "explanations": [
    {"feature": "experience_years", "contribution": 0.21},
    {"feature": "achievements_count", "contribution": 0.18}
  ]
}
```

## PHP Integration
- Add a small client utility to call `/predict` from `apply_promotion.php` and `review_applications.php`.
- Display probability and top reasons under the existing rule-based message.
- Store predictions in a new table `ml_predictions`:

```sql
CREATE TABLE IF NOT EXISTS ml_predictions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  application_id INT NOT NULL,
  faculty_id INT NOT NULL,
  approval_probability DECIMAL(5,4) NOT NULL,
  threshold DECIMAL(5,4) NOT NULL,
  decision ENUM('approve','review','reject') NOT NULL,
  reasons JSON DEFAULT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (application_id) REFERENCES promotion_applications(id) ON DELETE CASCADE,
  FOREIGN KEY (faculty_id) REFERENCES users(id) ON DELETE CASCADE
);
```

## Governance & Fairness
- Monitor model performance per department and designation to detect bias.
- Keep thresholds configurable; require admin override with remarks.
- Log predictions and admin decisions to compare outcomes and improve.

## Rollout
1. Phase 1: Shadow mode (compute predictions, don’t affect decisions).
2. Phase 2: Display probability to admins; collect feedback.
3. Phase 3: Use predictions to prioritize reviews; keep admin final control.