#!/usr/bin/env python3
import os
import sys
import subprocess
import pymysql as mysql
from datetime import datetime

def get_connection():
    return mysql.connect(
        host='localhost',
        user='projeto',
        password='Projeto@2025',
        database='projeto_cloud'
    )


def criar_ambiente(nome, cpu, memoria, programa):
    """Cria um novo ambiente de execução"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        output_file = f"/var/www/html/projeto-cloud/outputs/{nome}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        
        with open(output_file, 'w') as f:
            processo = subprocess.Popen(
                programa,
                shell=True,
                stdout=f,
                stderr=subprocess.STDOUT
            )
        
        cursor.execute(
            "INSERT INTO ambientes (nome, status, cpu, memoria, pid, output_file) VALUES (%s, %s, %s, %s, %s, %s)",
            (nome, 'em_execucao', cpu, memoria, processo.pid, output_file)
        )
        conn.commit()
        
        print(f"Ambiente criado com sucesso! ID: {cursor.lastrowid}, PID: {processo.pid}")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"Erro ao criar ambiente: {e}")

def listar_ambientes():
    """Lista todos os ambientes"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT id, nome, status, cpu, memoria, pid, created_at FROM ambientes")
        ambientes = cursor.fetchall()
        
        for amb in ambientes:
            print(f"ID: {amb[0]} | Nome: {amb[1]} | Status: {amb[2]} | CPU: {amb[3]} | Mem: {amb[4]} | PID: {amb[5]} | Criado: {amb[6]}")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"Erro ao listar ambientes: {e}")

def remover_ambiente(ambiente_id):
    """Remove um ambiente"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT pid FROM ambientes WHERE id = %s", (ambiente_id,))
        resultado = cursor.fetchone()
        
        if resultado:
            pid = resultado[0]
            try:
                os.kill(pid, 9)
            except:
                pass
            
            cursor.execute("UPDATE ambientes SET status = 'terminado' WHERE id = %s", (ambiente_id,))
            conn.commit()
            print(f"Ambiente {ambiente_id} removido com sucesso!")
        else:
            print("Ambiente não encontrado!")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"Erro ao remover ambiente: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: gerenciador.py [criar|listar|remover]")
        sys.exit(1)
    
    comando = sys.argv[1]
    
    if comando == "criar":
        nome = sys.argv[2]
        cpu = int(sys.argv[3])
        memoria = int(sys.argv[4])
        programa = sys.argv[5]
        criar_ambiente(nome, cpu, memoria, programa)
    elif comando == "listar":
        listar_ambientes()
    elif comando == "remover":
        ambiente_id = int(sys.argv[2])
        remover_ambiente(ambiente_id)

