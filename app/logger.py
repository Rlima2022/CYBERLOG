import logging
import os

LOG_DIR = "logs"
LOG_FILE = "logs/security.log"

# Cria pasta se não existir
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

# Configuração do log
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_info(message):
    logging.info(message)

def log_warning(message):
    logging.warning(message)

def log_error(message):
    logging.error(message)