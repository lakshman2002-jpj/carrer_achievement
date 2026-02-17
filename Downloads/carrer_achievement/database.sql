-- Create Database (consistent name used by config.php)
CREATE DATABASE IF NOT EXISTS carrier_advancement;
USE carrier_advancement;

-- Users Table (Admin + Faculty)
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role ENUM('admin','faculty') NOT NULL,
    department VARCHAR(100) DEFAULT NULL,
    designation VARCHAR(100) DEFAULT NULL,
    join_date DATE DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS achievements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    faculty_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    category VARCHAR(255) DEFAULT NULL,
    year INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (faculty_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS promotion_applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    faculty_id INT NOT NULL,
    current_designation VARCHAR(100) NOT NULL,
    target_designation VARCHAR(100) NOT NULL,
    status ENUM('Submitted','Under Review','Approved','Rejected') DEFAULT 'Submitted',
    remarks TEXT DEFAULT NULL,
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (faculty_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS notifications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    faculty_id INT NOT NULL,
    message TEXT NOT NULL,
    status ENUM('Unread','Read') NOT NULL DEFAULT 'Unread',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (faculty_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Evidence Files for Achievements (optional pre-creation; otherwise created dynamically in app)
CREATE TABLE IF NOT EXISTS achievement_files (
    id INT AUTO_INCREMENT PRIMARY KEY,
    achievement_id INT NOT NULL,
    user_id INT NOT NULL,
    original_name VARCHAR(255) NOT NULL,
    stored_path VARCHAR(500) NOT NULL,
    mime_type VARCHAR(150) DEFAULT NULL,
    size_bytes BIGINT DEFAULT NULL,
    checksum_sha256 CHAR(64) NOT NULL,
    duplicate_of_file_id INT DEFAULT NULL,
    verification_status ENUM('Pending','Verified','Rejected') DEFAULT 'Pending',
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX (achievement_id),
    INDEX (checksum_sha256),
    FOREIGN KEY (achievement_id) REFERENCES achievements(id) ON DELETE CASCADE
);

-- Use plaintext passwords for first login; app will auto-upgrade to hashed
INSERT INTO users (name, email, password, role, department, designation)
VALUES ('Admin User', 'admin@gmail.com', 'admin123', 'admin', 'Administration', 'System Admin');

INSERT INTO users (name, email, password, role, department, designation)
VALUES ('John Doe', 'john@gmail.com', 'john123', 'faculty', 'Computer Science', 'Assistant Professor');

INSERT INTO achievements (faculty_id, title, description, category, year)
VALUES (2, 'Published Research Paper', 'Published in IEEE Journal', 'Research', 2023);

INSERT INTO promotion_applications (faculty_id, current_designation, target_designation, status, remarks)
VALUES (2, 'Assistant Professor', 'Associate Professor', 'Submitted', NULL);

INSERT INTO notifications (faculty_id, message, status)
VALUES (2, 'Your promotion application has been received and is under review.', 'Unread');




