
print("Bem vindo a Central de Atendimento! O que gostaria de fazer? ")

print("[1] Falar com atendente")
print("[2] Segunda via de boleto")
print("[3] Cancelar serviço")
print("[4] Informações sobre planos")
print("[5] Sair")
atendimento= input("o que gostaria de fazer?: ")

match atendimento:
    case "1":
        print("Você falará com o atendente agora!")
    case "2":
        print("Você receberá no email sua segunda via do boleto")
    case "3":
        print("Seu serviço será cancelado")
    case "4":
        print("Informações sobre os planos logo abaixo")
    case "5":
        print()