<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');

$action = $_GET['action'] ?? '';

switch($action) {
    case 'listar':
        $output = shell_exec('cd /var/www/html/projeto-cloud && python3 scripts/gerenciador.py listar 2>&1');
        echo json_encode(['success' => true, 'output' => $output]);
        break;
        
    case 'criar':
        $nome = $_POST['nome'] ?? '';
        $cpu = $_POST['cpu'] ?? 1;
        $memoria = $_POST['memoria'] ?? 512;
        $programa = $_POST['programa'] ?? '';
        
        $cmd = sprintf('cd /var/www/html/projeto-cloud && python3 scripts/gerenciador.py criar %s %d %d "%s" 2>&1',
            escapeshellarg($nome),
            intval($cpu),
            intval($memoria),
            escapeshellarg($programa)
        );
        
        $output = shell_exec($cmd);
        echo json_encode(['success' => true, 'output' => $output]);
        break;
        
    case 'remover':
        $id = $_POST['id'] ?? 0;
        $cmd = sprintf('cd /var/www/html/projeto-cloud && python3 scripts/gerenciador.py remover %d 2>&1',
            intval($id)
        );
        
        $output = shell_exec($cmd);
        echo json_encode(['success' => true, 'output' => $output]);
        break;
        
    case 'ver_output':
        $arquivo = $_GET['arquivo'] ?? '';
        if(file_exists($arquivo)) {
            echo json_encode(['success' => true, 'content' => file_get_contents($arquivo)]);
        } else {
            echo json_encode(['success' => false, 'error' => 'Arquivo não encontrado']);
        }
        break;
        
    default:
        echo json_encode(['success' => false, 'error' => 'Ação inválida']);
}
?>
