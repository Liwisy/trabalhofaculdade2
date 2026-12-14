## Gerenciador de Campeonato Amador – Desafio Computacional (P3)

**Área:** Esporte

## Identificação

| Campo | Informação |
|---|---|
| **Instituição** | Universidade Federal do Maranhão (UFMA) |
| **Curso** | Bacharelado Interdisciplinar em Ciência e Tecnologia |
| **Disciplina** | Fundamentos da Computação |
| **Integrantes** | 1. Gabriel Gonçalves da Silveira<br>2. Gabriel da Silva Pereira<br>3. Samuel Jehwrys Chagas Santos<br>4. Antonio Guilherme Teixeira de Jesus<br>5. Israel Câmara |

---

## Etapa 1 – Compreensão do problema

**Qual problema será resolvido?**

A organização de campeonatos esportivos amadores (escolares, universitários, de atléticas e de bairro). Esses torneios costumam ser controlados em papel, em planilhas ou em grupos de mensagens, o que causa erros comuns: confrontos repetidos ou esquecidos, times jogando duas vezes na mesma rodada, pontuação somada errado e confusão nos critérios de desempate da classificação.

**Quem será beneficiado?**

Organizadores de torneios, árbitros, atletas e torcedores, que passam a ter uma tabela de jogos e uma classificação corretas e transparentes.

**Como a computação pode contribuir?**

Um programa pode gerar automaticamente a tabela de jogos sem repetições, registrar os placares e recalcular a classificação aplicando sempre as mesmas regras de pontuação e desempate. Isso elimina erros de conta e discussões sobre a tabela.

---

## Etapa 2 – Pensamento computacional

**Decomposição.** O problema foi dividido em partes menores:

1. Cadastrar os times participantes.
2. Gerar as rodadas (todos contra todos).
3. Registrar o placar de cada jogo.
4. Calcular pontos, vitórias, empates, derrotas, gols pró, gols contra e saldo de cada time.
5. Ordenar os times pelos critérios de desempate(pontos, vitórias, empates, derrotas, gols feitos e gols sofridos).
6. Exibir os jogos e a classificação.

**Padrões.**

- Todo jogo tem a mesma estrutura (rodada, time da casa, visitante, gols de cada lado) e é processado pela mesma regra: vitória vale 3 pontos, empate 1 e derrota 0.
- Todo time acumula as mesmas estatísticas.
- A geração da tabela segue um padrão repetitivo: um time fica fixo e os outros "giram" a cada rodada (método do círculo).
- O menu se repete (mostrar opções, ler a escolha, executar) até o usuário sair.

**Abstração.** Foram ignorados detalhes que não afetam a tabela ou a classificação, como nomes de jogadores, cartões, local e horário. Cada time é representado só pelo nome, e cada jogo só por rodada, mandante, visitante e placar.

**Estratégia de solução.**

- Guardar os dados em **listas paralelas**: a posição *j* de cada lista descreve o mesmo jogo (ou o mesmo time).
- Gerar a tabela pelo **método do círculo**: se o número de times for ímpar, acrescenta-se um "time fantasma" e quem o enfrenta folga na rodada. Com *n* times (par), há *n − 1* rodadas e *n(n − 1)/2* jogos.
- Calcular a classificação percorrendo todos os jogos disputados e somando as estatísticas de cada time.
- Ordenar a tabela com o **método da bolha**, comparando os critérios nesta ordem: pontos, vitórias, saldo de gols e gols pró.

---

## Etapa 3 – Representação da solução

### Entradas, processamento e saídas

| Entradas | Processamento | Saídas |
|---|---|---|
| Nomes dos times; número do jogo e gols de cada time; opção do menu | Validar dados, gerar rodadas, somar estatísticas, ordenar por critérios de desempate | Tabela de jogos por rodada e classificação na tela |

### Fluxograma

```mermaid
flowchart TD
    A([Início]) --> B[/Escolher: times de exemplo ou digitar/]
    B --> C[Guardar nomes na lista times]
    C --> D[Gerar rodadas pelo método do círculo]
    D --> E[/Exibir menu e ler opção/]
    E --> F{Opção?}
    F -- 1 --> G[/Exibir jogos por rodada/]
    G --> E
    F -- 2 --> H[/Ler número do jogo e gols/]
    H --> I{Dados válidos?}
    I -- Sim --> J[Gravar placar nas listas]
    I -- Não --> K[Mostrar erro]
    J --> E
    K --> E
    F -- 3 --> L[Zerar estatísticas dos times]
    L --> M[Percorrer jogos disputados e somar pontos e gols]
    M --> N[Ordenar times pelo método da bolha]
    N --> O[/Exibir classificação/]
    O --> E
    F -- 0 --> P([Fim])
```

##### Pseudocódigo

```text
INÍCIO
  ler os nomes dos times e guardar na lista "times"

  // geração da tabela (método do círculo)
  lista ← posições dos times (0, 1, 2, ...)
  SE quantidade de times é ímpar ENTÃO adicionar -1 (folga) à lista
  n ← tamanho da lista
  PARA rodada DE 1 ATÉ n − 1 FAÇA
    PARA i DE 0 ATÉ n/2 − 1 FAÇA
      casa ← lista[i]
      fora ← lista[n − 1 − i]
      SE casa ≠ -1 E fora ≠ -1 ENTÃO guardar o jogo (rodada, casa, fora, placar = -1)
    retirar o último da lista e inseri-lo na posição 1

  REPITA
    mostrar menu e ler opção
    SE opção = 1 ENTÃO mostrar os jogos agrupados por rodada
    SE opção = 2 ENTÃO
      ler número do jogo e gols
      SE dados são válidos ENTÃO guardar o placar
      SENÃO mostrar erro
    SE opção = 3 ENTÃO
      zerar pontos, vitórias, empates, derrotas, gols pró e gols contra
      PARA CADA jogo com placar registrado FAÇA
        somar gols dos dois times
        SE gols_casa > gols_fora ENTÃO casa ganha 3 pontos
        SENÃO SE gols_casa < gols_fora ENTÃO fora ganha 3 pontos
        SENÃO cada time ganha 1 ponto
      calcular saldo ← gols pró − gols contra
      ordenar os times (bolha) por pontos, vitórias, saldo e gols pró
      mostrar a tabela
  ATÉ opção = 0
FIM
```

### Representação dos dados

Os dados ficam em **listas paralelas** (a posição *j* de cada lista pertence ao mesmo jogo ou ao mesmo time). Exemplo com 4 times e os dois primeiros jogos:

| Lista | Exemplo | Significado |
|---|---|---|
| `times` | `["Tigres", "Leões", "Águias", "Lobos"]` | Nome de cada time (a posição na lista identifica o time) |
| `jogo_rodada` | `[1, 1, 2, ...]` | Rodada de cada jogo |
| `jogo_casa` | `[0, 1, 0, ...]` | Posição do time mandante |
| `jogo_fora` | `[3, 2, 2, ...]` | Posição do time visitante |
| `jogo_gols_casa` | `[2, 1, -1, ...]` | Gols do mandante (`-1` = jogo ainda não disputado) |
| `jogo_gols_fora` | `[0, 1, -1, ...]` | Gols do visitante |
| `pontos`, `vitorias`, `empates`, `derrotas`, `gols_pro`, `gols_contra`, `saldo` | `[6, 5, 2, 2]` | Estatísticas de cada time, na mesma ordem de `times` |

No exemplo, o jogo 1 é `times[0]` contra `times[3]`, isto é, **Tigres 2 x 0 Lobos**.

---

## Etapa 4 – Implementação

Arquivo: [`campeonato.py`](campeonato.py) (Python 3, sem bibliotecas externas).

Conceitos de sala de aula aplicados: variáveis e tipos de dados, entrada (`input`) e saída (`print`), conversão de tipos, condicionais (`if`, `elif`, `else`), laços (`while` e `for`), listas (`append`, `pop`, `insert`, índices), validação de entrada com `isdecimal()` (verifica se o texto tem só dígitos antes de converter com `int()`) e ordenação manual (método da bolha).

### Como executar

```bash
python campeonato.py
```

Na primeira tela, escolha a opção 1 para usar times de exemplo ou a 2 para digitar os seus.

### Exemplo de execução

Com os times de exemplo e os seis placares lançados, a classificação fica:

```text
=== CLASSIFICAÇÃO ===
 # TIME      P   J   V   E   D  GP  GC   SG
 1 Tigres    6   3   2   0   1   6   4    2
 2 Leões     5   3   1   2   0   3   2    1
 3 Águias   2   3   0   2   1   5   6   -1
 4 Lobos     2   3   0   2   1   2   4   -2
```

Placares usados: Tigres 2x0 Lobos, Leões 1x1 Águias, Tigres 3x2 Águias, Lobos 0x0 Leões, Tigres 1x2 Leões, Águias 2x2 Lobos. Águias e Lobos empatam em pontos e vitórias, e o saldo de gols decide a posição.

### Testes realizados

| Teste | Resultado |
|---|---|
| 4 times (par) | 3 rodadas e 6 jogos |
| 5 times (ímpar) | 5 rodadas e 10 jogos, sem confronto repetido e sem time jogando duas vezes na mesma rodada |
| Classificação com os 6 placares acima | Conferida à mão: confere com a tabela exibida |
| Número de jogo inexistente ou texto no lugar do número | Mostra "Jogo inválido" |
| Gols negativos, decimais, vazios ou com texto | Mostra erro e não registra |
| Caracteres especiais no lugar de números (como `²`) | Tratados como entrada inválida, sem travar o programa |
| Placares muito grandes (3 dígitos) | Colunas da classificação continuam alinhadas |
| 300 campeonatos aleatórios (2 a 9 times) comparados com um cálculo independente | Nenhuma divergência |
| Nome de time vazio ou repetido | Pede outro nome |
| Quantidade de times menor que 2 ou não numérica | Pede novamente |

### Limitações e melhorias futuras

- Os dados não são salvos: ao fechar o programa, o campeonato é perdido. Uma melhoria é gravar em arquivo.
- Só há turno único (ida). Dá para incluir returno e mata-mata.
- Quando virem funções (`def`), o código pode ser reorganizado em blocos reutilizáveis.
- Também é possível criar interface gráfica ou web e exportar a tabela.

---

## Etapa 5 – Reflexão crítica (testemunhos)

As reflexões abaixo são sugestões de texto para cada integrante revisar e adaptar de acordo com o que realmente aprendeu e realizou durante a disciplina.

### Gabriel Gonçalves da Silveira

A disciplina foi fundamental para minha compreensão da utilização da computação para resolver problemas do dia a dia. Participar do desenvolvimento do projeto, desenvolveu minhas habilidades de identificar problemas e pensamento lógico para solucioná-los. Foi possível compreender e relacionar conceitos como variáveis, listas, estruturas condicionais e laços de repetição com uma situação prática. Vale ressaltar que pude perceber a importância de dividir um problema em etapas menores para facilitar a construção de uma solução.

### Gabriel da Silva Pereira

O trabalho ajudou a compreender como transformar uma necessidade real em um algoritmo. Aprendi que é importante organizar as informações, definir as entradas e saídas e estabelecer uma sequência lógica para resolver o problema. A aplicação desses conceitos no programa de campeonato mostrou como a programação pode automatizar tarefas e reduzir erros.

### Samuel Jehwrys Chagas Santos

Com a atividade, pude reforçar meus conhecimentos sobre lógica de programação e pensamento computacional. A criação da tabela de jogos e o cálculo da classificação demonstraram a utilidade das listas, dos comandos condicionais e das estruturas de repetição. Também aprendi que testar o programa é essencial para identificar e corrigir possíveis erros.

### Antonio Guilherme Teixeira de Jesus

A realização do projeto permitiu aplicar na prática os conteúdos estudados em Fundamentos da Computação. Entendi melhor como decompor um problema, identificar os dados necessários e elaborar uma estratégia para chegar ao resultado. O desenvolvimento do gerenciador mostrou como um algoritmo bem organizado pode facilitar a administração de um campeonato.

### Israel Câmara

Durante a elaboração do trabalho, percebi que a computação está presente em diversas atividades do dia a dia e pode tornar processos mais simples e organizados. O projeto contribuiu para meu aprendizado sobre algoritmos, organização de dados e programação em Python. Também mostrou a importância do trabalho em equipe e da colaboração para desenvolver uma solução.

## 👥 Desenvolvedores 
[Samuel Jehwrys](https://github.com/liwisy)
[Israel Câmara Serra](https://github.com/raeelcs)
[Guilherme de Jesus](https://github.com/seance00)
[Gabriel Pereira](https://github.com/gabrielpereira2-bit)


