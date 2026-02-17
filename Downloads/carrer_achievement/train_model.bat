@echo off
REM Windows batch script to train ML model
REM Run this from the project directory

echo ========================================
echo Faculty Promotion ML Model Training
echo ========================================
echo.

echo Step 1: Loading dataset into database...
php load_training_dataset.php
echo.

if %errorlevel% neq 0 (
    echo ERROR: Failed to load dataset!
    pause
    exit /b 1
)

echo Step 2: Training ML model...
python train_ml_model.py
echo.

if %errorlevel% neq 0 (
    echo ERROR: Failed to train model!
    echo Please ensure Python and required packages are installed.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Training Complete!
echo ========================================
echo The trained model is now active in your application.
echo.
pause




