# 🔐 CyberLog

# 🔐 CyberLog

Sistema de monitoramento de logs com foco em segurança, desenvolvido em Python.

---

## 🚀 Funcionalidades

* Registro de logs de segurança
* Detecção de tentativas de login inválidas
* Bloqueio de IP após múltiplas falhas
* Simulação de ataque brute force

---

## 🛠 Tecnologias

* Python
* Logging (biblioteca padrão)

---

## 📂 Estrutura do Projeto

```bash
cyberlog/
│
├── app/
│   ├── main.py
│   ├── monitor.py
│   ├── security.py
│   ├── logger.py
│
├── logs/
├── README.md
```

---

## ▶️ Como executar

```bash
python -m app.main
```

---

## 🧪 Exemplo de uso

Simulação de múltiplas tentativas de login inválidas:

```bash
IP: 192.168.0.1
Senha: 123
Senha: 456
Senha: 789
```

Resultado:

```bash
IP bloqueado
```

---

## 📄 Exemplo de log

```bash
2026-03-19 14:00:00 - ERROR - Falha no login - IP: 192.168.0.1
2026-03-19 14:00:03 - ERROR - Falha no login - IP: 192.168.0.1
2026-03-19 14:00:05 - WARNING - IP BLOQUEADO: 192.168.0.1
2026-03-19 14:00:10 - ERROR - Tentativa de acesso de IP bloqueado: 192.168.0.1
```

---

## 🚨 Comportamento de Segurança

* O sistema monitora tentativas por IP
* Após **3 falhas consecutivas**, o IP é bloqueado
* Novas tentativas são registradas como eventos críticos
* Logs são armazenados para análise posterior

---

## 🎯 Objetivo

Projeto criado para estudo de cybersecurity e simulação de mecanismos de defesa, com foco em práticas de **Blue Team / SOC**.

---

## 📌 Observações

* Projeto educacional
* Não utiliza banco de dados (versão inicial)
* Pode ser expandido para APIs, dashboards e análise de logs

---
