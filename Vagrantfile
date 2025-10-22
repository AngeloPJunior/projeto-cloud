# -*- mode: ruby -*-
# vi: set ft=ruby :

Vagrant.configure("2") do |config|
  # Define a box base (Ubuntu 22.04 LTS)
  config.vm.box = "ubuntu/jammy64"
  
  # Configurações de hostname
  config.vm.hostname = "projetocloud"
  
  # Configuração de rede - permite acesso via IP
  config.vm.network "private_network", ip: "192.168.47.132"
  
  # Sincroniza a pasta do projeto com a VM
  config.vm.synced_folder ".", "/vagrant"
  
  # Configurações do provider (VirtualBox/VMware)
  config.vm.provider "virtualbox" do |vb|
    vb.name = "projeto-cloud"
    vb.memory = "4096"
    vb.cpus = 2
  end
  
  config.vm.provider "vmware_desktop" do |v|
    v.vmx["memsize"] = "4096"
    v.vmx["numvcpus"] = "2"
  end
  
  # Provisioning - Instalação e configuração automática
  config.vm.provision "shell", inline: <<-SHELL
    # Atualizar sistema
    apt-get update
    apt-get upgrade -y
    
    # Instalar Apache, MySQL, PHP e dependências
    apt-get install -y apache2 mysql-server php libapache2-mod-php php-mysql git
    apt-get install -y python3 python3-pip python3-pymysql
    
    # Habilitar e iniciar Apache
    systemctl enable apache2
    systemctl start apache2
    
    # Configurar MySQL
    mysql -e "CREATE DATABASE IF NOT EXISTS projeto_cloud;"
    mysql -e "CREATE USER IF NOT EXISTS 'projeto'@'localhost' IDENTIFIED BY 'Projeto@2025';"
    mysql -e "GRANT ALL PRIVILEGES ON projeto_cloud.* TO 'projeto'@'localhost';"
    mysql -e "FLUSH PRIVILEGES;"
    
    # Criar tabela de ambientes
    mysql projeto_cloud -e "CREATE TABLE IF NOT EXISTS ambientes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(100) NOT NULL,
        status VARCHAR(20) NOT NULL,
        cpu INT,
        memoria INT,
        pid INT,
        output_file VARCHAR(255),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );"
    
    # Criar estrutura de diretórios do projeto
    mkdir -p /var/www/html/projeto-cloud/scripts
    mkdir -p /var/www/html/projeto-cloud/outputs
    mkdir -p /var/www/html/projeto-cloud/logs
    
    # Copiar arquivos do projeto (se existirem na pasta sincronizada)
    if [ -d "/vagrant/scripts" ]; then
        cp -r /vagrant/scripts/* /var/www/html/projeto-cloud/scripts/
        cp /vagrant/*.php /var/www/html/projeto-cloud/ 2>/dev/null || true
        cp /vagrant/*.html /var/www/html/projeto-cloud/ 2>/dev/null || true
    fi
    
    # Definir permissões corretas
    chown -R www-data:www-data /var/www/html/projeto-cloud
    chmod -R 755 /var/www/html/projeto-cloud
    chmod +x /var/www/html/projeto-cloud/scripts/*.py 2>/dev/null || true
    
    # Mensagem de sucesso
    echo "=========================================="
    echo "Ambiente configurado com sucesso!"
    echo "Acesse: http://192.168.47.132/projeto-cloud/"
    echo "=========================================="
  SHELL
end
