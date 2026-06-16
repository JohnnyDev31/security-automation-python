# Automated Vulnerability Scanning & Remediation Script

## 📌 Project Overview
This project is an automated security tool developed in Python designed to simulate the workflow of a SecOps (Security Operations) analyst. It performs automated local asset scanning, analyzes installed software versions against a security compliance baseline, raises warnings for identified vulnerabilities, and automatically simulates the patching/remediation process.

Additionally, the script generates structural audit logs and exports a structured JSON security report, which can easily be integrated into SIEM platforms or GRC (Governance, Risk, and Compliance) dashboards.

---

## 🛠️ Core Features & Cybersecurity Concepts Applied
* **Vulnerability Management:** Simulates automated patch management and baseline enforcement for third-party software.
* **Structured Logging:** Implements Python's `logging` library to generate dual-output compliance logs (Standard Output & Persistent `.log` files) using proper severity levels (`INFO`, `WARNING`).
* **SIEM-Ready Output:** Generates a structured JSON payload (`relatorio_seguranca.json`) detailing the execution timestamp, detected threats, and remediation actions taken.
* **DevSecOps Automation:** Reduces human error and Mean Time to Remediate (MTTR) by automating repetitive security hardening tasks.

---

## 📂 Project Structure
* `automacao_seguranca.py`: The main Python script containing the scanning, analysis, and remediation logic.
* `security_scan.log`: Persistent log file generated automatically during runtime for audit trails.
* `relatorio_security.json`: Structured report file mapping the inventory posture and remediation history.

---

## 🚀 How to Run the Project

1. Ensure you have Python 3.x installed on your environment.
2. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/REPOS_NAME.git](https://github.com/YOUR_USERNAME/REPOS_NAME.git)
3.Run the security automation script: 
 python automacao_seguranca.py
4. Expected Output Example (terminal Logs):
2026-06-16 16:48:19,857 [INFO] === SCRIPT DE SEGURANÇA INICIADO ===
2026-06-16 16:48:19,857 [INFO] Iniciando varredura preventiva de ativos locais...
2026-06-16 16:48:19,857 [INFO] Cruzando versões instaladas com a política de segurança...
2026-06-16 16:48:19,858 [WARNING] Vulnerabilidade Detectada! google-chrome na versão 114.0.5735.198. Mínima exigida: 120.0.0.0
2026-06-16 16:48:19,858 [WARNING] Vulnerabilidade Detectada! openssl na versão 1.1.1t. Mínima exigida: 3.0.0
2026-06-16 16:48:19,858 [INFO] Iniciando processo de remediação automatizada para 2 ativo(s)...
2026-06-16 16:48:19,858 [INFO] Executando patch preventivo para o componente: google-chrome...
2026-06-16 16:48:19,858 [INFO] Simulando atualização do google-chrome para a versão 120.0.0.0 com sucesso.
2026-06-16 16:48:19,858 [INFO] Executando patch preventivo para o componente: openssl...
2026-06-16 16:48:19,858 [INFO] Simulando atualização do openssl para a versão 3.0.0 com sucesso.
2026-06-16 16:48:19,859 [INFO] Relatório de segurança gerado com sucesso em formato JSON: 'relatorio_seguranca.json'
2026-06-16 16:48:19,859 [INFO] === PROCESSO DE DEFESA CONCLUÍDO COM SUCESSO ===