from app.monitor import login

def main():
    while True:
        ip = input("Digite o IP: ")
        senha = input("Digite a senha: ")

        resultado = login(ip, senha)
        print(resultado)

if __name__ == "__main__":
    main()