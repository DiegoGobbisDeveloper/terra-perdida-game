
print("=== Terra Perdida Game ===")

# Escolha do heroi

while True:

    print("\nEscolha o seu heroi")
    print("1 - Arqueiro")
    print("2 - Guerreiro")
    print("3 - Elfo")

    hero = int(input("\nEscolha o seu heroi: "))

    if hero == 1:
        print("\nVocê escolheu o Arqueiro")
        nome_hero = "Arqueiro"
        ataque = 20
        vida = 100
        defesa = 50
        break

    elif hero == 2:
        print("\nVocê escolheu o Guerreiro")
        nome_hero = "Guerreiro"
        ataque = 100
        vida = 100
        defesa = 50
        break

    elif hero == 3:
        print("\nVocê escolheu o Elfo")
        nome_hero = "Elfo"
        ataque = 100
        vida = 100
        defesa = 50
        break

    else:
        print("\nEscolha uma opção válida")


# Inicio da fase

print("\n=== Terra do Fogo ===")

while True:

    print("\nDeseja começar esse nível?")
    print("1 - Sim")
    print("2 - Não")

    start = int(input("\nEscolha: "))

    if start == 1:
        print("\nVamos começar!")
        break

    elif start == 2:
        print("\nObrigado por jogar!")
        break

    else:
        print("\nEscolha uma opção válida")


if start == 1:

    print("\nNo ano de 1150, na antiga Terra Média, um meteoro caiu na terra antiga, transformando a terra em um ambiente hostil.")

    print("\nA terra transcendeu ao caos, sendo dividida entre Terra do Fogo, Terra da Água, Terra da Terra e Terra do Caos.")

    print("\nO primeiro ser que dominou as províncias foi o Caos. Ele levantou seus irmãos: Fogo, Terra e Água.")

    print("\nSua missão é restaurar a vida na Terra Antiga. Destrua os seres que trouxeram o mal!")

    print(f"\nOlá, {nome_hero}! Você deve destruir todos os inimigos da Terra do Fogo!")

    print("\nSua primeira missão é destruir os soldados do leste do fogo!")

    # Lista de inimigos
    inimigos = [
        {"nome": "Soldado do Leste", "vida": 80, "dano": 15},
        {"nome": "Guerreiro do Fogo", "vida": 100, "dano": 25}
    ]

    # Combate

    for inimigo in inimigos:

        vida_inimigo = inimigo["vida"]
        vida_original = inimigo["vida"]
        dano_inimigo = inimigo["dano"]

        print("\nOs inimigos chegaram!")
        print("\nInimigo:", inimigo["nome"])
        print("Sua vida:", vida)
        print("Vida do inimigo:", vida_inimigo)

        while vida > 0 and vida_inimigo > 0:

            acao = int(input("\n1 - Atacar\n2 - Defender\nEscolha: "))

            if acao == 1:

                print("\nVocê atacou!")

                vida_inimigo -= ataque

                print("Vida do inimigo:", vida_inimigo)

                if vida_inimigo <= 0:

                    print("\nVocê derrotou o inimigo!")

                    # Recompensa de vida
                    vida_ganha = vida_original // 2
                    vida += vida_ganha

                    # Recompensa de ataque
                    ataque_ganho = dano_inimigo // 2
                    ataque += ataque_ganho

                    print("\nVocê recebeu recompensas!")
                    print("Vida recebida:", vida_ganha)
                    print("Sua nova vida:", vida)
                    print("Ataque recebido:", ataque_ganho)
                    print("Seu novo ataque:", ataque)

                    break

            elif acao == 2:

                print("\nVocê escolheu defender!")

                dano_recebido = dano_inimigo * (1 - defesa / 100)
                vida -= dano_recebido

                print("Você recebeu dano reduzido!")
                print("Sua vida:", vida)

            else:

                print("\nEscolha uma opção válida!")
                continue

            # Ataque do inimigo
            if vida_inimigo > 0:

                print("\nO inimigo está atacando!")

                if acao == 1:
                    vida -= dano_inimigo
                else:
                    print("Você já reduziu o dano com sua defesa!")

                print("Sua vida:", vida)

                if vida <= 0:
                    print("\nVocê foi derrotado!")
                    break

        if vida <= 0:
            print("\nFim de jogo!")
            break

        print("\nParabéns! Você venceu esse inimigo!")

    # Verificar conclusão da fase

    if vida > 0:
        print("\nParabéns! Você derrotou todos os inimigos da Terra do Fogo!")
        print("\nSua vida final:", vida)
        print("Seu ataque final:", ataque)
        print("\nPrepare-se para enfrentar o chefe da Terra do Fogo!")

else:
    print("\nJogo encerrado.")
