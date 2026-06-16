import json
import logging
import os
from datetime import datetime

# CONFIGURAÇÃO DE LOG: O script vai registrar tudo na tela E em um arquivo .log
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("security_scan.log", encoding="utf-8"),
        logging.StreamHandler()  # Mostra no terminal também
    ]
)

# 1. ETAPA DE VARREDURA (SCAN)
def escanear_sistema():
    logging.info("Iniciando varredura preventiva de ativos locais...")
    
    # Simulando um inventário de softwares instalados e suas versões atuais
    inventario_softwares = {
        "google-chrome": "114.0.5735.198",
        "wireshark": "4.2.1",
        "openssl": "1.1.1t"  # Versão antiga e vulnerável
    }
    return inventario_softwares

# 2. ETAPA DE ANÁLISE DE VULNERABILIDADES
def analisar_riscos(softwares_instalados):
    logging.info("Cruzando versões instaladas com a política de segurança...")
    
    # Definindo nossa "Lista de Versões Mínimas Seguras" (Linha de Base / Baseline)
    BASELINE_SEGURANCA = {
        "google-chrome": "120.0.0.0",
        "wireshark": "4.0.0",
        "openssl": "3.0.0"  # Exige uma versão grande mais recente devido a falhas críticas
    }
    
    softwares_vulneraveis = {}
    
    for software, versao_atual in softwares_instalados.items():
        versao_minima = BASELINE_SEGURANCA.get(software)
        
        # Uma comparação simples de strings/números para simular a checagem
        if versao_atual < versao_minima:
            logging.warning(f"Vulnerabilidade Detectada! {software} na versão {versao_atual}. Mínima exigida: {versao_minima}")
            softwares_vulneraveis[software] = {
                "versao_atual": versao_atual,
                "versao_exigida": versao_minima,
                "status": "Pendente de Correção"
            }
            
    return softwares_vulneraveis

# 3. ETAPA DE REMEDIAÇÃO AUTOMÁTICA
def aplicar_correcao(softwares_vulneraveis):
    if not softwares_vulneraveis:
        logging.info("Nenhum software vulnerável encontrado. Sistema em conformidade.")
        return {}
    
    logging.info(f"Iniciando processo de remediação automatizada para {len(softwares_vulneraveis)} ativo(s)...")
    
    relatorio_remediacao = {}
    
    for software, dados in softwares_vulneraveis.items():
        logging.info(f"Executando patch preventivo para o componente: {software}...")
        
        # Aqui simulamos o comando de atualização que rodaria no sistema operacional
        # Ex: 'winget upgrade' no Windows ou 'apt-get install --only-upgrade' no Linux
        logging.info(f"Simulando atualização do {software} para a versão {dados['versao_exigida']} com sucesso.")
        
        relatorio_remediacao[software] = {
            "vulnerabilidade_remediada": True,
            "data_correcao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "metodo": "Atualização Automática de Pacote de Terceiros"
        }
        
    return relatorio_remediacao

# 4. ETAPA DE GERAÇÃO DO RELATÓRIO (OUTPUT PARA GRC / SIEM)
def gerar_relatorio_final(dados_correcao):
    nome_arquivo = "relatorio_seguranca.json"
    
    # Estruturando os dados em um formato limpo
    payload_relatorio = {
        "nome_scanner": "AutoRemediate-Python-Script",
        "timestamp_execucao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "acoes_executadas": dados_correcao
    }
    
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        json.dump(payload_relatorio, f, indent=4, ensure_ascii=False)
        
    logging.info(f"Relatório de segurança gerado com sucesso em formato JSON: '{nome_arquivo}'")

# --- EXECUÇÃO DO FLUXO PRINCIPAL ---
if __name__ == "__main__":
    logging.info("=== SCRIPT DE SEGURANÇA INICIADO ===")
    
    # Passo 1: Scan
    ativos = escanear_sistema()
    
    # Passo 2: Análise
    vulnerabilidades = analisar_riscos(ativos)
    
    # Passo 3: Correção
    correcoes_feitas = aplicar_correcao(vulnerabilidades)
    
    # Passo 4: Relatório técnico
    gerar_relatorio_final(correcoes_feitas)
    
    logging.info("=== PROCESSO DE DEFESA CONCLUÍDO COM SUCESSO ===")