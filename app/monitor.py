from app.logger import log_info, log_error
from app.security import register_failed_attempt, is_blocked

def login(ip, password):
    # Verifica se já está bloqueado
    if is_blocked(ip):
        log_error(f"Tentativa de acesso de IP bloqueado: {ip}")
        return "IP bloqueado."

    # Simulação de senha correta
    if password == "123456":
        log_info(f"Login bem-sucedido - IP: {ip}")
        return "Login realizado com sucesso!"
    else:
        log_error(f"Falha no login - IP: {ip}")
        register_failed_attempt(ip)
        return "Senha incorreta."