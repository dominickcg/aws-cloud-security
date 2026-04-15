#!/bin/bash
yum update -y
yum install -y httpd php php-mysqli

cat > /var/www/html/index.php << 'PHPEOF'
<?php
$host = getenv('DB_HOST');
$user = getenv('DB_USER');
$pass = getenv('DB_PASS');
$db   = getenv('DB_NAME');

$conn = new mysqli($host, $user, $pass, $db);

if ($conn->connect_error) {
    die("Error de conexion: " . $conn->connect_error);
}

// Crear tabla si no existe
$conn->query("CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(100),
    email VARCHAR(100)
)");

// Insertar datos de ejemplo si la tabla esta vacia
$result = $conn->query("SELECT COUNT(*) as count FROM employees");
$row = $result->fetch_assoc();
if ($row['count'] == 0) {
    $conn->query("INSERT INTO employees (name, department, email) VALUES
        ('Ana Garcia', 'Ingenieria', 'ana@example.com'),
        ('Carlos Lopez', 'Ventas', 'carlos@example.com'),
        ('Maria Rodriguez', 'Recursos Humanos', 'maria@example.com')");
}

$searchResult = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $search = $_POST['search'];
    // VULNERABILIDAD INTENCIONAL: Sin sanitizacion (SQLi)
    $sql = "SELECT * FROM employees WHERE name LIKE '%$search%'";
    $res = $conn->query($sql);
    if ($res && $res->num_rows > 0) {
        $searchResult .= '<table border="1"><tr><th>ID</th><th>Nombre</th><th>Departamento</th><th>Email</th></tr>';
        while ($row = $res->fetch_assoc()) {
            // VULNERABILIDAD INTENCIONAL: Sin htmlspecialchars (XSS)
            $searchResult .= "<tr><td>{$row['id']}</td><td>{$row['name']}</td><td>{$row['department']}</td><td>{$row['email']}</td></tr>";
        }
        $searchResult .= '</table>';
    } else {
        // VULNERABILIDAD INTENCIONAL: Refleja entrada sin escape (XSS)
        $searchResult = "<p>No se encontraron resultados para: $search</p>";
    }
}
?>
<html>
<head><title>Busqueda de Empleados</title></head>
<body>
<h1>Busqueda de Empleados</h1>
<form method="POST">
    <input type="text" name="search" placeholder="Buscar empleado...">
    <button type="submit">Buscar</button>
</form>
<?php echo $searchResult; ?>
</body>
</html>
PHPEOF

systemctl start httpd
systemctl enable httpd
