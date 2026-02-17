<?php
session_start();
if (!isset($_SESSION['user_id']) || $_SESSION['role'] != 'admin') {
    header("Location: index.php");
    exit();
}
?>
<!DOCTYPE html>
<html>
<head>
    <title>Admin Dashboard</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
<div class="container-small">
    <h2>Admin Dashboard</h2>
    <ul>
        <li><a href="view_faculties.php">View Faculty List</a></li>
        <li><a href="review_applications.php">Review Promotion Applications</a></li>
        <li><a href="review_achievements_files.php">Review Achievement Files</a></li>
        <li><a href="reports.php">Generate Reports</a></li>
        <li><a href="send_notifications.php">Send Notifications</a></li>
        <li><a href="logout.php">Logout</a></li>
    </ul>
</div>
</body>
</html>
