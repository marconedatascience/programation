# Modulo 03 - PyAutoGUI: Automacao Desktop

## Sobre Este Modulo

Neste modulo voce vai aprender a usar o PyAutoGUI para automatizar tarefas no desktop. O PyAutoGUI permite controlar o mouse, teclado e capturar a tela, possibilitando automatizar qualquer aplicativo.

## Conteudo

### Aulas Teoricas

1. **Controle do Mouse** - Mover, clicar, arrastar, scroll
2. **Controle do Teclado** - Digitar, atalhos, teclas especiais
3. **Captura de Tela** - Screenshots, localizacao de imagens
4. **Caixas de Dialogo** - Alertas, confirmacoes, inputs
5. **Seguranca** - Failsafe, pausas, tratamento de erros

### Exemplos Praticos

| Arquivo | Descricao |
|---|---|
| `exemplos/01_controle_mouse.py` | Movimentos, cliques e scroll do mouse |
| `exemplos/02_controle_teclado.py` | Digitacao, atalhos e teclas especiais |
| `exemplos/03_capturas_tela.py` | Screenshots e localizacao de elementos |
| `exemplos/04_caixas_dialogo.py` | Alertas, confirmacoes e inputs |
| `exemplos/05_automacao_arquivos.py` | Organizacao automatica de arquivos |
| `exemplos/06_automacao_planilhas.py` | Automacao de planilhas Excel |

### Exercicios

| Arquivo | Descricao |
|---|---|
| `exercicios/exercicio_01.py` | Automatizar abertura de aplicativos |
| `exercicios/exercicio_02.py` | Organizar arquivos por tipo |

## Conceitos Importantes

### Seguranca (FAILSAFE)

```python
import pyautogui

# Ativar failsafe (mover mouse pro canto = para o script)
pyautogui.FAILSAFE = True

# Adicionar pausa entre acoes
pyautogui.PAUSE = 0.5
```

### Coordenadas da Tela

```python
# Tamanho da tela
largura, altura = pyautogui.size()

# Posicao do mouse
x, y = pyautogui.position()

# Verificar se coordenada esta na tela
pyautogui.onScreen(500, 300)  # True ou False
```

### Controle do Mouse

```python
# Mover para posicao absoluta
pyautogui.moveTo(100, 200, duration=1)

# Mover relativamente
pyautogui.moveRel(50, 0, duration=0.5)

# Clicar
pyautogui.click(100, 200)
pyautogui.doubleClick(100, 200)
pyautogui.rightClick(100, 200)

# Scroll
pyautogui.scroll(5)   # Para cima
pyautogui.scroll(-5)  # Para baixo
```

### Controle do Teclado

```python
# Digitar texto
pyautogui.typewrite("Hello World", interval=0.05)

# Teclas especiais
pyautogui.press("enter")
pyautogui.press("tab")

# Combinacoes de teclas
pyautogui.hotkey("ctrl", "c")  # Copiar
pyautogui.hotkey("ctrl", "v")  # Colar
pyautogui.hotkey("alt", "f4")  # Fechar janela
```

## Proximo Modulo

Apos completar os exemplos e exercicios, va para o [Modulo 04 - Projetos Praticos](../modulo_04_projetos_praticos/README.md).
