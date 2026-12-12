# =====================================================================
# Gerenciador de Campeonato Amador - Desafio Computacional (P3)
#
# Problema: campeonatos amadores são organizados em papel ou planilha,
# o que gera erros na tabela de jogos e na classificação.
#
# Solução: o programa gera a tabela de jogos (todos contra todos),
# registra os placares e calcula a classificação.
#
# Conceitos usados: variáveis, entrada e saída, condicionais (if/elif/else),
# laços (while e for), listas, validação de dados e ordenação manual
# (método da bolha).
#
# Obs.: texto.isdecimal() é True quando o texto tem só dígitos (0 a 9),
# ou seja, quando é seguro converter com int(texto).
# =====================================================================

# ---------------------------------------------------------------------
# 1) ENTRADA: escolher/cadastrar os times
# ---------------------------------------------------------------------
print("=== CAMPEONATO AMADOR ===")
print("1) Usar times de exemplo")
print("2) Digitar os times")
escolha = input("Escolha: ")
while escolha != "1" and escolha != "2":
    escolha = input("Opção inválida. Digite 1 ou 2: ")

times = []  # lista com o nome de cada time

if escolha == "1":
    times = ["Tigres", "Leões", "Águias", "Lobos"]
else:
    texto = input("Quantos times? ")
    while not texto.isdecimal() or int(texto) < 2:
        texto = input("Digite um número inteiro maior ou igual a 2: ")
    quantidade = int(texto)

    for i in range(quantidade):
        nome = input("Nome do time " + str(i + 1) + ": ").strip()
        while nome == "" or nome in times:
            nome = input("Nome vazio ou repetido. Digite outro: ").strip()
        times.append(nome)

q = len(times)  # quantidade de times

# largura da coluna de nomes (para alinhar as tabelas na tela)
largura = 0
for nome in times:
    if len(nome) > largura:
        largura = len(nome)

# ---------------------------------------------------------------------
# 2) PROCESSAMENTO: gerar a tabela de jogos (método do círculo)
#
# Os times são representados pelas suas posições na lista "times"
# (0, 1, 2, ...). O valor -1 representa "folga" (usado quando o número
# de times é ímpar). A cada rodada, o primeiro time fica fixo e os
# outros giram.
#
# Cada jogo é guardado em listas paralelas: o jogo número j usa a
# posição j de todas as listas abaixo.
# ---------------------------------------------------------------------
jogo_rodada = []
jogo_casa = []
jogo_fora = []
jogo_gols_casa = []  # -1 significa "jogo ainda não disputado"
jogo_gols_fora = []

lista = []
for t in range(q):
    lista.append(t)
if q % 2 == 1:
    lista.append(-1)  # "time fantasma": quem enfrentá-lo folga
n = len(lista)

for rodada in range(1, n):
    for i in range(n // 2):
        casa = lista[i]
        fora = lista[n - 1 - i]
        if casa != -1 and fora != -1:
            jogo_rodada.append(rodada)
            jogo_casa.append(casa)
            jogo_fora.append(fora)
            jogo_gols_casa.append(-1)
            jogo_gols_fora.append(-1)
    # gira a lista: o último passa para a segunda posição
    ultimo = lista.pop()
    lista.insert(1, ultimo)

total_jogos = len(jogo_casa)
print("\nTabela gerada com", total_jogos, "jogos em", n - 1, "rodadas.")

# ---------------------------------------------------------------------
# 3) MENU PRINCIPAL (repete até o usuário digitar 0)
# ---------------------------------------------------------------------
opcao = ""
while opcao != "0":
    print("\n=== MENU ===")
    print("1) Ver jogos")
    print("2) Registrar resultado")
    print("3) Ver classificação")
    print("0) Sair")
    opcao = input("Escolha: ")

    # ---------------- 1) Ver jogos ----------------
    if opcao == "1":
        rodada_atual = 0
        for j in range(total_jogos):
            if jogo_rodada[j] != rodada_atual:
                rodada_atual = jogo_rodada[j]
                print("\n--- Rodada " + str(rodada_atual) + " ---")
            if jogo_gols_casa[j] == -1:
                placar = "  x  "
            else:
                placar = " " + str(jogo_gols_casa[j]) + " x " + str(jogo_gols_fora[j]) + " "
            print("[" + str(j + 1) + "] " + times[jogo_casa[j]].ljust(largura)
                  + placar + times[jogo_fora[j]])

    # ---------------- 2) Registrar resultado ----------------
    elif opcao == "2":
        texto = input("Número do jogo: ")
        if not texto.isdecimal() or int(texto) < 1 or int(texto) > total_jogos:
            print("Jogo inválido.")
        else:
            j = int(texto) - 1
            gols_a = input("Gols de " + times[jogo_casa[j]] + ": ")
            gols_b = input("Gols de " + times[jogo_fora[j]] + ": ")
            if gols_a.isdecimal() and gols_b.isdecimal():
                jogo_gols_casa[j] = int(gols_a)
                jogo_gols_fora[j] = int(gols_b)
                print("Resultado registrado.")
            else:
                print("Gols inválidos (use números inteiros, sem sinal). Nada foi registrado.")

    # ---------------- 3) Ver classificação ----------------
    elif opcao == "3":
        # estatísticas de cada time (posição t = time t)
        pontos = [0] * q
        disputados = [0] * q
        vitorias = [0] * q
        empates = [0] * q
        derrotas = [0] * q
        gols_pro = [0] * q
        gols_contra = [0] * q
        saldo = [0] * q

        # percorre todos os jogos já disputados e soma as estatísticas
        for j in range(total_jogos):
            if jogo_gols_casa[j] != -1:
                c = jogo_casa[j]
                f = jogo_fora[j]
                gc = jogo_gols_casa[j]
                gf = jogo_gols_fora[j]

                disputados[c] += 1
                disputados[f] += 1
                gols_pro[c] += gc
                gols_contra[c] += gf
                gols_pro[f] += gf
                gols_contra[f] += gc

                if gc > gf:
                    vitorias[c] += 1
                    pontos[c] += 3
                    derrotas[f] += 1
                elif gc < gf:
                    vitorias[f] += 1
                    pontos[f] += 3
                    derrotas[c] += 1
                else:
                    empates[c] += 1
                    empates[f] += 1
                    pontos[c] += 1
                    pontos[f] += 1

        for t in range(q):
            saldo[t] = gols_pro[t] - gols_contra[t]

        # ordem = lista com as posições dos times, que vamos ordenar
        ordem = []
        for t in range(q):
            ordem.append(t)

        # ordenação pelo método da bolha. Critérios de desempate, em ordem:
        # pontos, vitórias, saldo de gols, gols pró.
        for i in range(q - 1):
            for k in range(q - 1 - i):
                a = ordem[k]
                b = ordem[k + 1]
                troca = False
                if pontos[b] > pontos[a]:
                    troca = True
                elif pontos[b] == pontos[a]:
                    if vitorias[b] > vitorias[a]:
                        troca = True
                    elif vitorias[b] == vitorias[a]:
                        if saldo[b] > saldo[a]:
                            troca = True
                        elif saldo[b] == saldo[a]:
                            if gols_pro[b] > gols_pro[a]:
                                troca = True
                if troca:
                    ordem[k] = b
                    ordem[k + 1] = a

        # mostra a tabela
        print("\n=== CLASSIFICAÇÃO ===")
        print(" # " + "TIME".ljust(largura) + "    P   J   V   E   D  GP  GC   SG")
        for posicao in range(q):
            t = ordem[posicao]
            linha = str(posicao + 1).rjust(2) + " " + times[t].ljust(largura)
            linha = linha + str(pontos[t]).rjust(5)
            linha = linha + str(disputados[t]).rjust(4)
            linha = linha + str(vitorias[t]).rjust(4)
            linha = linha + str(empates[t]).rjust(4)
            linha = linha + str(derrotas[t]).rjust(4)
            linha = linha + str(gols_pro[t]).rjust(4)
            linha = linha + str(gols_contra[t]).rjust(4)
            linha = linha + str(saldo[t]).rjust(5)
            print(linha)

    # ---------------- 0) Sair ----------------
    elif opcao == "0":
        print("Até logo!")

    else:
        print("Opção inválida.")
