#!/usr/bin/env python3
"""
Train ML model for faculty promotion prediction using the dataset.
Uses logistic regression to match the existing PHP implementation.
"""

import csv
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pymysql
from configparser import ConfigParser
import json

def load_csv_data(csv_file='promotion_dataset.csv'):
    """Load data from CSV file"""
    X = []
    y = []
    
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Features: experience_years, achievements_count, is_assistant, is_associate, is_professor
            features = [
                int(row['experience_years']),
                int(row['achievements_count']),
                int(row['is_assistant']),
                int(row['is_associate']),
                int(row['is_professor'])
            ]
            X.append(features)
            y.append(int(row['status_approved']))
    
    return np.array(X), np.array(y)

def load_db_data(host='localhost', user='root', password='sravan', database='carrier_advancement'):
    """Load training data from database"""
    try:
        conn = pymysql.connect(host=host, user=user, password=password, database=database)
        cursor = conn.cursor()
        
        query = """
            SELECT experience_years, achievements_count, is_assistant, is_associate, is_professor, status_approved
            FROM ml_training_data
        """
        cursor.execute(query)
        data = cursor.fetchall()
        
        X = []
        y = []
        for row in data:
            X.append([int(row[0]), int(row[1]), int(row[2]), int(row[3]), int(row[4])])
            y.append(int(row[5]))
        
        cursor.close()
        conn.close()
        
        return np.array(X), np.array(y)
    except Exception as e:
        print(f"Error loading from database: {e}")
        print("Falling back to CSV file...")
        return None, None

def train_model(X, y):
    """Train logistic regression model"""
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print("=" * 60)
    print("Training Logistic Regression Model")
    print("=" * 60)
    print(f"Training samples: {len(X_train)}")
    print(f"Test samples: {len(X_test)}")
    
    # Train model
    model = LogisticRegression(random_state=42, max_iter=1000)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"\nModel Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Rejected', 'Approved']))
    
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    return model, accuracy

def extract_coefficients(model):
    """Extract model coefficients in format compatible with PHP"""
    # Model format: z = b0 + b1*x1 + b2*x2 + ... + b5*x5
    # Features: [experience_years, achievements_count, is_assistant, is_associate, is_professor]
    
    intercept = model.intercept_[0]
    coefs = model.coef_[0]
    
    coefficients = {
        'b0': float(intercept),
        'b_experience': float(coefs[0]),
        'b_achievements': float(coefs[1]),
        'b_is_assistant': float(coefs[2]),
        'b_is_associate': float(coefs[3]),
        'b_is_professor': float(coefs[4]),
        'threshold_approve': 0.70,  # Default threshold
        'threshold_review': 0.40     # Default threshold
    }
    
    return coefficients

def save_to_database(coefficients, host='localhost', user='root', password='sravan', database='carrier_advancement'):
    """Save trained coefficients to database"""
    try:
        conn = pymysql.connect(host=host, user=user, password=password, database=database)
        cursor = conn.cursor()
        
        # Check if trained model exists
        check_query = "SELECT id FROM ml_model_coeffs WHERE name='trained' LIMIT 1"
        cursor.execute(check_query)
        exists = cursor.fetchone()
        
        if exists:
            # Update existing
            update_query = """
                UPDATE ml_model_coeffs SET
                    b0 = %s, b_experience = %s, b_achievements = %s,
                    b_is_assistant = %s, b_is_associate = %s, b_is_professor = %s,
                    threshold_approve = %s, threshold_review = %s
                WHERE name = 'trained'
            """
            cursor.execute(update_query, (
                coefficients['b0'], coefficients['b_experience'], coefficients['b_achievements'],
                coefficients['b_is_assistant'], coefficients['b_is_associate'], coefficients['b_is_professor'],
                coefficients['threshold_approve'], coefficients['threshold_review']
            ))
            print("\n✓ Updated 'trained' model coefficients in database")
        else:
            # Insert new
            insert_query = """
                INSERT INTO ml_model_coeffs 
                (name, b0, b_experience, b_achievements, b_is_assistant, b_is_associate, b_is_professor, threshold_approve, threshold_review)
                VALUES ('trained', %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(insert_query, (
                coefficients['b0'], coefficients['b_experience'], coefficients['b_achievements'],
                coefficients['b_is_assistant'], coefficients['b_is_associate'], coefficients['b_is_professor'],
                coefficients['threshold_approve'], coefficients['threshold_review']
            ))
            print("\n✓ Saved 'trained' model coefficients to database")
        
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"\n✗ Error saving to database: {e}")
        print("You can manually update ml_model_coeffs table with these values:")
        return False

def save_to_file(coefficients, filename='ml_coefficients.json'):
    """Save coefficients to JSON file as backup"""
    with open(filename, 'w') as f:
        json.dump(coefficients, f, indent=4)
    print(f"\n✓ Coefficients saved to {filename}")

def main():
    print("=" * 60)
    print("Faculty Promotion ML Model Training")
    print("=" * 60)
    
    # Try loading from database first, fall back to CSV
    X, y = load_db_data()
    if X is None:
        print("\nLoading data from CSV file...")
        X, y = load_csv_data()
    
    if X is None or len(X) == 0:
        print("✗ Error: No data loaded!")
        return
    
    print(f"\nLoaded {len(X)} training samples")
    print(f"Features: [experience_years, achievements_count, is_assistant, is_associate, is_professor]")
    
    # Train model
    model, accuracy = train_model(X, y)
    
    # Extract coefficients
    coefficients = extract_coefficients(model)
    
    print("\n" + "=" * 60)
    print("Trained Model Coefficients")
    print("=" * 60)
    print(f"b0 (intercept):        {coefficients['b0']:.6f}")
    print(f"b_experience:          {coefficients['b_experience']:.6f}")
    print(f"b_achievements:        {coefficients['b_achievements']:.6f}")
    print(f"b_is_assistant:        {coefficients['b_is_assistant']:.6f}")
    print(f"b_is_associate:        {coefficients['b_is_associate']:.6f}")
    print(f"b_is_professor:        {coefficients['b_is_professor']:.6f}")
    print(f"threshold_approve:     {coefficients['threshold_approve']:.4f}")
    print(f"threshold_review:      {coefficients['threshold_review']:.4f}")
    
    # Save to database
    save_to_database(coefficients)
    
    # Save to file as backup
    save_to_file(coefficients)
    
    print("\n" + "=" * 60)
    print("Training Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Update ml_predict.php to use 'trained' model instead of 'default'")
    print("2. Or modify mlGetCoefficients() to use trained coefficients by default")
    print("3. Test predictions with real data")

if __name__ == '__main__':
    main()



