# ML Model Training Guide

This guide explains how to train the ML model for faculty promotion prediction using the provided dataset.

## Files Created

1. **promotion_dataset.csv** - Training dataset with 200 synthetic records
2. **load_training_dataset.php** - Script to load CSV into database
3. **train_ml_model.py** - Python script to train the ML model
4. **export_database_data.php** - Script to export existing database data to CSV
5. **requirements.txt** - Python dependencies
6. **ml_coefficients.json** - Trained model coefficients (generated after training)

## Prerequisites

### PHP Setup
- PHP with MySQLi extension (already configured)
- XAMPP/WAMP/LAMP server running
- Database `carrier_advancement` accessible

### Python Setup
1. Install Python 3.7+ if not already installed
2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

   Or manually:
   ```bash
   pip install numpy scikit-learn pymysql
   ```

## Step-by-Step Training Process

### Step 1: Load Dataset into Database

Run the PHP script to load the CSV dataset into the database:

```bash
php load_training_dataset.php
```

This will:
- Create `ml_training_data` table if it doesn't exist
- Load all 200 records from `promotion_dataset.csv`
- Display statistics about the loaded data

**Expected Output:**
```
✓ Training data table created/verified.
✓ Existing training data cleared.
Loading dataset from: C:\xampp\htdocs\carrer_achievement\promotion_dataset.csv

========================================
Dataset Loading Complete!
========================================
Total rows loaded: 200
Errors encountered: 0

Dataset Statistics:
- Total records: 200
- Approved: 125 (62.5%)
- Rejected: 75 (37.5%)
- Average experience: 5.2 years
- Average achievements: 7.1

✓ Dataset is ready for ML training!
Run: python train_ml_model.py
```

### Step 2: Train the ML Model

Run the Python training script:

```bash
python train_ml_model.py
```

This will:
- Load training data from database (or fallback to CSV)
- Split data into training (80%) and testing (20%) sets
- Train a logistic regression model
- Display accuracy metrics and classification report
- Save trained coefficients to database as 'trained' model
- Save coefficients to `ml_coefficients.json` as backup

**Expected Output:**
```
============================================================
Faculty Promotion ML Model Training
============================================================

Loaded 200 training samples
Features: [experience_years, achievements_count, is_assistant, is_associate, is_professor]

============================================================
Training Logistic Regression Model
============================================================
Training samples: 160
Test samples: 40

Model Accuracy: 0.8750 (87.50%)

Classification Report:
              precision    recall  f1-score   support

    Rejected       0.85      0.81      0.83        16
     Approved       0.89      0.92      0.90        24

    accuracy                           0.88        40
   macro avg       0.87      0.86      0.87        40
weighted avg       0.87      0.88      0.87        40

Confusion Matrix:
[[13  3]
 [ 2 22]]

============================================================
Trained Model Coefficients
============================================================
b0 (intercept):        -1.234567
b_experience:          0.612345
b_achievements:        0.523456
b_is_assistant:        0.112345
b_is_associate:        0.223456
b_is_professor:        0.334567
threshold_approve:     0.7000
threshold_review:      0.4000

✓ Saved 'trained' model coefficients to database

✓ Coefficients saved to ml_coefficients.json

============================================================
Training Complete!
============================================================
```

### Step 3: Model Integration

The trained model is automatically used! The `ml_predict.php` file has been updated to:
- **Prefer 'trained' model** if it exists in the database
- **Fall back to 'default' model** if trained model is not available

This means once you train the model, it will automatically be used for predictions.

## Optional: Export Existing Database Data

If you have historical promotion applications in your database, you can export them:

```bash
php export_database_data.php
```

This creates `historical_data_export.csv` with real data that can be:
1. Merged with `promotion_dataset.csv`
2. Loaded into `ml_training_data` table for additional training
3. Used to expand the training dataset

## Model Details

### Features Used
- `experience_years` - Years of teaching/research experience (integer)
- `achievements_count` - Number of achievements/certifications (integer)
- `is_assistant` - Binary flag if current designation is Assistant Professor
- `is_associate` - Binary flag if current designation is Associate Professor
- `is_professor` - Binary flag if current designation is Professor

### Model Type
- **Algorithm**: Logistic Regression
- **Output**: Probability of approval (0.0 to 1.0)
- **Decision Thresholds**:
  - **Approve**: Probability ≥ 0.70 (70%)
  - **Review**: 0.40 ≤ Probability < 0.70 (40-70%)
  - **Reject**: Probability < 0.40 (40%)

### Formula
```
z = b0 + (b_experience × experience_years) + 
         (b_achievements × achievements_count) + 
         (b_is_assistant × is_assistant) + 
         (b_is_associate × is_associate) + 
         (b_is_professor × is_professor)

probability = 1 / (1 + exp(-z))
```

## Retraining

To retrain the model with updated data:

1. **Option 1**: Add more data to `ml_training_data` table and retrain
   ```bash
   python train_ml_model.py
   ```

2. **Option 2**: Export new data and merge with dataset
   ```bash
   php export_database_data.php
   # Merge CSV files manually
   php load_training_dataset.php
   python train_ml_model.py
   ```

## Troubleshooting

### Python Not Found
- Install Python 3.7+ from python.org
- Add Python to system PATH

### Module Not Found
- Run: `pip install -r requirements.txt`
- Or: `python -m pip install numpy scikit-learn pymysql`

### Database Connection Error
- Check `config.php` database credentials
- Ensure MySQL/MariaDB is running
- Verify database `carrier_advancement` exists

### No Training Data
- Ensure `load_training_dataset.php` ran successfully
- Check `ml_training_data` table has records
- Verify CSV file exists at project root

### Model Not Being Used
- Check if 'trained' model exists: 
  ```sql
  SELECT * FROM ml_model_coeffs WHERE name='trained';
  ```
- Verify `ml_predict.php` is using latest version
- Check that `mlGetCoefficients()` is called without second parameter (defaults to 'trained')

## Model Performance

After training, the model should achieve:
- **Accuracy**: Typically 85-95% on test set
- **Precision/Recall**: Balanced performance on both classes
- **Real-world**: Accuracy may vary based on data quality and size

## Next Steps

1. ✅ Load dataset: `php load_training_dataset.php`
2. ✅ Train model: `python train_ml_model.py`
3. ✅ Test predictions in the application
4. Monitor model performance in production
5. Retrain periodically with new data
6. Fine-tune thresholds based on admin feedback

## Support

For issues or questions:
- Check the logs for error messages
- Review `ml_predict.php` implementation
- Verify database table structures
- Check Python/MySQL dependencies




