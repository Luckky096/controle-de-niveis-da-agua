from colorama import Fore, Style

niveis = ["Nível 1 - Muito baixo (crítico)",
"Nível 2 - Baixo",
"Nível 3 - Médio",
"Nível 4 - Alto",
"Nível 5 - Muito Alto (alerta)"]

def colorir(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    
nivel_atual = 4

cor = colorir(nivel_atual)
print("Nível do reservatório:", cor + str(nivel_atual) + Style.RESET_ALL)
print("Situação:", cor + niveis[nivel_atual - 1 ] + Style.RESET_ALL)

print(Style.RESET_ALL)