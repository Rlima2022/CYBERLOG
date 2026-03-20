from app.logger import log_warning

MAX_ATTEMPTS = 3

failed_attempts = {}
blocked_ips = {}

def register_failed_attempt(ip):
    if ip not in failed_attempts:
        failed_attempts[ip] = 0

    failed_attempts[ip] += 1

    # Se passar do limite → bloqueia
    if failed_attempts[ip] >= MAX_ATTEMPTS:
        blocked_ips[ip] = True
        log_warning(f"IP BLOQUEADO: {ip}")

def is_blocked(ip):
    return ip in blocked_ips