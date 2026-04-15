#!/bin/bash
set -e

# Variables inyectadas por CloudFormation
DB_HOST="${LabDatabase.Endpoint.Address}"
DB_USER="admin"
DB_PASS="${ContrasenaRDS}"
DB_NAME="tribunal"
BUCKET_RESOLUCIONES="${BucketResoluciones}"
BUCKET_DOCUMENTOS="${BucketDocumentos}"
REGION="${AWS::Region}"

# Instalar dependencias
dnf install -y httpd php php-mysqli

# Escribir archivo de credencial en texto plano (vulnerabilidad intencional)
cat > /var/www/html/db-config.php << 'DBCFG'
<?php
DBCFG
cat >> /var/www/html/db-config.php << DBCFGVARS
\$db_host = "$DB_HOST";
\$db_user = "$DB_USER";
\$db_pass = "$DB_PASS";
\$db_name = "$DB_NAME";
\$bucket_resoluciones = "$BUCKET_RESOLUCIONES";
\$bucket_documentos = "$BUCKET_DOCUMENTOS";
\$region = "$REGION";
?>
DBCFGVARS

# Crear aplicación PHP del portal ciudadano
cat > /var/www/html/index.php << 'PHPAPP'
<?php
require_once 'db-config.php';
$conn = new mysqli($db_host, $db_user, $db_pass, $db_name);
$results = [];
$keyword = '';
if (isset($_GET['keyword']) && !empty($_GET['keyword'])) {
    $keyword = $_GET['keyword'];
    $stmt = $conn->prepare("SELECT id, titulo, fecha, tipo_proceso, estado, documento_s3_key FROM resoluciones WHERE titulo LIKE ?");
    $search = "%$keyword%";
    $stmt->bind_param("s", $search);
    $stmt->execute();
    $results = $stmt->get_result()->fetch_all(MYSQLI_ASSOC);
    $stmt->close();
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Tribunal de Control Constitucional - Portal de Gestión Documental</title>
</head>
<body>
    <h1>Tribunal de Control Constitucional</h1>
    <h2>Portal de Gestión Documental y Jurisdiccional</h2>
    <form method="GET" action="/">
        <label for="keyword">Buscar resoluciones:</label>
        <input type="text" id="keyword" name="keyword" value="<?php echo htmlspecialchars($keyword); ?>" placeholder="Palabra clave">
        <button type="submit">Buscar</button>
    </form>
    <?php if (!empty($results)): ?>
    <table border="1">
        <tr><th>Título</th><th>Fecha</th><th>Tipo de Proceso</th><th>Estado</th><th>Documento</th></tr>
        <?php foreach ($results as $row): ?>
        <tr>
            <td><?php echo htmlspecialchars($row['titulo']); ?></td>
            <td><?php echo htmlspecialchars($row['fecha']); ?></td>
            <td><?php echo htmlspecialchars($row['tipo_proceso']); ?></td>
            <td><?php echo htmlspecialchars($row['estado']); ?></td>
            <td>
                <?php if (!empty($row['documento_s3_key'])): ?>
                <a href="https://<?php echo $bucket_resoluciones; ?>.s3.<?php echo $region; ?>.amazonaws.com/<?php echo $row['documento_s3_key']; ?>">Descargar</a>
                <?php endif; ?>
            </td>
        </tr>
        <?php endforeach; ?>
    </table>
    <?php elseif (!empty($keyword)): ?>
    <p>No se encontraron resoluciones para: <?php echo htmlspecialchars($keyword); ?></p>
    <?php endif; ?>
</body>
</html>
PHPAPP

# Crear base de datos y tablas en RDS
mysql -h "$DB_HOST" -u "$DB_USER" -p"$DB_PASS" << 'SQLEOF'
CREATE DATABASE IF NOT EXISTS tribunal;
USE tribunal;
CREATE TABLE IF NOT EXISTS resoluciones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    fecha DATE NOT NULL,
    tipo_proceso VARCHAR(100) NOT NULL,
    estado VARCHAR(50) NOT NULL,
    documento_s3_key VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT IGNORE INTO resoluciones (id, titulo, fecha, tipo_proceso, estado, documento_s3_key) VALUES
(1, 'Resolución 001-2024-TC', '2024-03-15', 'Inconstitucionalidad', 'Publicada', 'resoluciones/resolucion-001-2024.pdf'),
(2, 'Resolución 002-2024-TC', '2024-04-22', 'Hábeas Corpus', 'Firmada', 'resoluciones/resolucion-002-2024.pdf'),
(3, 'Sentencia 1996-001-TC', '1996-07-10', 'Amparo', 'Archivada', 'sentencias/sentencia-historica-1996.pdf'),
(4, 'Resolución 003-2024-TC', '2024-05-10', 'Hábeas Data', 'En revisión', NULL),
(5, 'Resolución 004-2024-TC', '2024-06-01', 'Cumplimiento', 'Publicada', NULL),
(6, 'Resolución 005-2023-TC', '2023-11-20', 'Conflicto Competencial', 'Archivada', NULL),
(7, 'Resolución 006-2024-TC', '2024-07-15', 'Inconstitucionalidad', 'Firmada', NULL),
(8, 'Sentencia 2023-002-TC', '2023-09-05', 'Amparo', 'Publicada', NULL);
SQLEOF

# Iniciar y habilitar httpd
systemctl start httpd
systemctl enable httpd
