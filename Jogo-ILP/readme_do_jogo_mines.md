# Mines (Campo Minado de Risco)

Um jogo de estratégia, sorte e gerenciamento de risco desenvolvido em **Python** com a biblioteca **Pygame**. Inspirado no clássico formato *Mines*, o jogador precisa revelar casas seguras em um tabuleiro $5 \times 5$ enquanto decide a hora certa de parar para garantir seus pontos no ranking da turma.

---

## Como Funciona

1. **Configuração Inicial (Menu):**
   - O jogador digita seu nome (até 16 caracteres) para identificação no ranking.
   - Escolhe um dos **4 modos de dificuldade**, que alteram diretamente a quantidade de minas escondidas no tabuleiro de $25$ casas:
     - **Casual:** $5$ minas ($20$ casas seguras)
     - **Médio:** $10$ minas ($15$ casas seguras)
     - **Insano:** $15$ minas ($10$ casas seguras)
     - **Duvido!:** $20$ minas ($5$ casas seguras)

2. **Durante a Partida:**
   - O jogador clica nas células fechadas da matriz $5 \times 5$.
   - **Acerto (Casa Segura):** A célula fica verde com um ícone de *check*, a tela pisca rapidamente em verde e uma quantidade de pontos é somada à **rodada atual** (pontos pendentes).
   - **Erro (Mina):** A célula fica vermelha com uma bomba, a tela pisca em vermelho, todo o tabuleiro é revelado e o jogador **perde os pontos pendentes da rodada atual**.
   - **Parar e Salvar:** A qualquer momento, antes de clicar em uma bomba, o jogador pode clicar em **"Parar e Salvar pontuação"** para transferir os pontos da rodada para o seu *score* salvo e registrar seu maior recorde no arquivo `ranking.json`.

3. **Ranking da Turma:**
   - Os recordes são salvos localmente no arquivo `ranking.json` e exibidos em ordem decrescente (do maior para o menor *score*), destacando a posição do jogador atual.

---

## Objetivos

- **Objetivo Principal:** Acumular a maior pontuação possível revelando casas seguras e saber o momento exato de parar antes de acertar uma mina.
- **Objetivo Competitivo:** Alcançar o topo do **Ranking da Turma**, superando os recordes dos colegas nos diferentes níveis de risco.

---

## A Matemática do Jogo

A pontuação do jogo não é fixa: ela cresce dinamicamente conforme o risco aumenta. Para isso, o sistema utiliza o conceito de **probabilidade restante** a cada clique.

Seja:
- $T = 5 \times 5 = 25$ o total de casas do tabuleiro;
- $M$ a quantidade de minas do modo escolhido ($5$, $10$, $15$ ou $20$);
- $a$ a quantidade de acertos anteriores na rodada;
- $B = 100$ a pontuação base.

A cada clique, o número de casas restantes ($C_r$) e de casas seguras restantes ($S_r$) são dados por:

$$C_r = T - a$$

$$S_r = C_r - M$$

O **fator de risco** ($F_r$) é o inverso da probabilidade de acertar uma casa segura naquela tentativa:

$$P(\text{acerto}) = \frac{S_r}{C_r} \implies F_r = \frac{1}{P(\text{acerto})} = \frac{C_r}{S_r}$$

Por fim, os pontos ganhos no acerto atual são calculados e arredondados pela fórmula:

$$\text{Pontos} = \text{round}(B \cdot F_r) = \text{round}\left(100 \cdot \frac{C_r}{S_r}\right)$$

> **Na prática:** quanto menos casas seguras sobram no tabuleiro (ou mais minas existem no modo escolhido), menor é a probabilidade de acerto e maior é a recompensa em pontos por cada clique bem-sucedido.

Além disso, o layout da interface também utiliza cálculos geométricos para centralizar a grade $5 \times 5$ automaticamente na janela de $1500 \times 900$ pixels, levando em conta o tamanho das células ($96\text{ px}$) e o espaçamento entre elas ($12\text{ px}$).

---

## Estrutura de Arquivos

- `main.py`: Código-fonte principal do jogo (interface, eventos, lógica da matriz e sistema de ranking).
- `ranking.json`: Gerado automaticamente pelo jogo para armazenar os recordes salvos.
- `assets/`: Pasta contendo os ícones utilizados no tabuleiro (`check.png` e `bomb.png`).

---

## Como Executar

1. Certifique-se de ter o **Python 3** e a biblioteca **Pygame** instalados:
   ```bash
   pip install pygame
   ```
2. Mantenha o arquivo `main.py` na mesma pasta que o diretório `assets/`.
3. Execute o jogo no terminal:
   ```bash
   python main.py
   ```

---

## Nota sobre o Desenvolvimento

Este projeto foi desenvolvido com o auxílio parcial de ferramentas de Inteligência Artificial, utilizadas principalmente para apoiar na estruturação da mecânica do jogo (como o controle de estados das telas, lógica de cálculo de risco e persistência do ranking em JSON). Todo o código gerado foi devidamente revisado, testado, comentado e compreendido por mim para garantir o funcionamento correto e o aprendizado dos conceitos envolvidos.