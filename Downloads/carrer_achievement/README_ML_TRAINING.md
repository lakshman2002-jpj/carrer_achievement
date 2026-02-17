# Quick Start: ML Model Training

## 🚀 Quick Training (Windows)

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run training:**
   ```bash
   train_model.bat
   ```

That's it! The trained model will automatically be used by your application.

---

## 📋 Manual Steps

### Step 1: Load Dataset
```bash
php load_training_dataset.php
```

### Step 2: Train Model
```bash
python train_ml_model.py
```

---

## 📁 Files Overview

| File | Purpose |
|------|---------|
| `promotion_dataset.csv` | Training dataset (200 records) |
| `load_training_dataset.php` | Load CSV into database |
| `train_ml_model.py` | Train logistic regression model |
| `export_database_data.php` | Export existing data to CSV |
| `requirements.txt` | Python dependencies |
| `train_model.bat` | Windows batch script (quick start) |

---

## ✅ Verification

After training, verify the model:

1. **Check database:**
   ```sql
   SELECT * FROM ml_model_coeffs WHERE name='trained';
   ```

2. **Test in application:**
   - Apply for promotion
   - Check ML prediction in review page
   - Verify probability scores

---

## 📖 Full Documentation

See `docs/ML_TRAINING_GUIDE.md` for complete documentation.

---

## ❓ Troubleshooting

- **Python not found?** Install Python 3.7+ from python.org
- **Module errors?** Run: `pip install -r requirements.txt`
- **Database errors?** Check `config.php` credentials




