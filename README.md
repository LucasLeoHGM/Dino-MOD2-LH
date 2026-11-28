# 🦖 Mega Dino Runner

Um jogo *endless runner* inspirado no dinossauro do Chrome, feito em **Python** com **Pygame**. Corra, pule e abaixe para desviar de cactos e pássaros enquanto a velocidade do jogo aumenta a cada 100 pontos.

> Projeto desenvolvido como parte do módulo 2 do curso. Este repositório é um fork de [JessicaUmeda/Dino-MOD2-T3](https://github.com/JessicaUmeda/Dino-MOD2-T3), com modificações de Lucas Henrique Gomes Medeiros.

---

## ✨ Funcionalidades

- **Menu inicial** com tela de "pressione para começar" e, após cada derrota, tela de *game over* com a pontuação da última partida e o número de mortes.
- **Controles simples**: pular e abaixar com o teclado.
- **Obstáculos variados**: cactos pequenos, cactos grandes e pássaros (com animação de voo).
- **Dificuldade progressiva**: a velocidade do jogo aumenta a cada 100 pontos.
- **Power-ups** (escudo, martelo, tênis e coração), com contagem regressiva do tempo restante exibida na tela.
- **Trilha sonora dinâmica**: a música de fundo muda conforme o número de mortes do jogador (ao atingir 4 e 8 mortes).
- **Efeitos sonoros** para pulo, power-up, morte e botas.
- **Cenário animado**: fundo com rolagem contínua e nuvens decorativas.
- **Sprites diferentes** do dinossauro para cada estado (normal, escudo e martelo) em corrida, pulo e agachamento.

## 🎮 Controles

| Tecla | Ação |
|---|---|
| `↑` ou `W` | Pular |
| `↓` ou `S` | Abaixar |
| Qualquer tecla (no menu) | Iniciar / reiniciar o jogo |

## 🚀 Como executar

### Pré-requisitos

- [Python 3.8+](https://www.python.org/downloads/)
- `pip`

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/LucasLeoHGM/Dino-MOD2-LH.git
cd Dino-MOD2-LH

# 2. (Opcional) Crie e ative um ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Rode o jogo
python main.py
```

> ⚠️ **Windows recomendado:** alguns caminhos de áudio do projeto usam barra invertida (`\`), então em Linux/macOS os sons podem não carregar sem ajustes. Veja a seção [Problemas conhecidos](#-problemas-conhecidos).

## 🗂️ Estrutura do projeto

```
Dino-MOD2-LH/
├── dino_runner/
│   ├── components/      # Lógica do jogo (Game, Dinosaur, obstáculos, power-ups, nuvens...)
│   ├── utils/           # Constantes: tamanho da tela, FPS, sprites e sons
│   └── ...              # Imagens e sons do jogo
├── main.py              # Ponto de entrada
├── requirements.txt     # Dependências (pygame)
├── Yikes!.ttf           # Fonte customizada
└── .gitignore
```

## ⚙️ Detalhes técnicos

- **Linguagem:** Python
- **Biblioteca:** [Pygame](https://www.pygame.org/)
- **Janela:** 1100 × 600 px
- **Taxa de quadros:** 30 FPS
- **Arquitetura:** classe `Game` controla o *loop* principal (`execute` → `run` → `events` / `update` / `draw`) e delega para gerenciadores de obstáculos, power-ups, nuvens e para o jogador.

## 🐛 Problemas conhecidos

Pontos identificados na leitura do código, bons candidatos para melhorias futuras:

- Caminhos de áudio com `\` quebram em Linux/macOS; usar `os.path.join` ou `pathlib` resolve.
- `pygame.mixer.stop` é chamado sem parênteses, então a música anterior não é interrompida ao trocar de faixa.
- Em `Dinosaur.jump()`, a aterrissagem atribui `dino_rect_y` em vez de `dino_rect.y`, podendo afetar a posição final do pulo.
- O agachar depende da tecla estar pressionada a cada frame, pois o estado é limpo logo após a atualização.
- `display.update()` e `display.flip()` são chamados juntos no `draw`; apenas um é necessário.
- Typo na mensagem de power-up: "secounds" → "seconds".
- O martelo possui sprite, mas não tem constante de tipo correspondente em `constants.py`.

## 🛣️ Ideias de evolução

- [ ] Placar com recorde (*high score*) salvo em arquivo
- [ ] Menu de pausa
- [ ] Mais tipos de obstáculos e power-ups
- [ ] Ciclo dia/noite durante a partida
- [ ] Suporte multiplataforma para os caminhos de assets

## 🙌 Créditos

- Projeto base: [JessicaUmeda/Dino-MOD2-T3](https://github.com/JessicaUmeda/Dino-MOD2-T3)
- Modificações e manutenção: [Lucas Henrique Gomes Medeiros](https://github.com/LucasLeoHGM)
- Inspirado no jogo do dinossauro do Google Chrome.

## 📄 Licença

Este repositório ainda não possui um arquivo de licença. Adicione um (por exemplo, MIT) caso queira permitir o reuso do código.
