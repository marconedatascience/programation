# Modulo 01 - Introducao e Configuracao do Ambiente

## O que e Automacao?

Automacao e o processo de usar software para executar tarefas repetitivas sem intervencao humana. No dia a dia, gastamos muito tempo com tarefas como:

- Preencher formularios
- Copiar dados entre sistemas
- Baixar arquivos
- Enviar e-mails repetitivos
- Organizar arquivos
- Extrair informacoes de sites

Com Python, podemos automatizar todas essas tarefas!

## Playwright vs PyAutoGUI: Quando Usar Cada Um?

### Playwright
- **Tipo**: Automacao de navegadores web
- **Quando usar**:
  - Interagir com paginas web
  - Fazer web scraping
  - Preencher formularios online
  - Fazer login automatico em sites
  - Testes automatizados de aplicacoes web
- **Vantagens**:
  - Rapido e confiavel
  - Funciona em modo headless (sem abrir o navegador)
  - Suporta Chrome, Firefox e Safari
  - Espera automatica por elementos

### PyAutoGUI
- **Tipo**: Automacao de desktop
- **Quando usar**:
  - Automatizar aplicativos desktop (Excel, Word, etc.)
  - Controlar mouse e teclado
  - Interagir com qualquer programa na tela
  - Tarefas que nao sao baseadas em navegador
- **Vantagens**:
  - Funciona com qualquer aplicativo
  - Simples de usar
  - Reconhecimento de imagem na tela
  - Controle total do mouse e teclado

## Tabela Comparativa

| Caracteristica | Playwright | PyAutoGUI |
|---|---|---|
| Tipo de automacao | Web (navegador) | Desktop (tela) |
| Velocidade | Muito rapido | Moderado |
| Confiabilidade | Alta | Media |
| Modo headless | Sim | Nao |
| Reconhecimento de imagem | Nao | Sim |
| Multiplataforma | Sim | Sim |
| Curva de aprendizado | Media | Baixa |

## Configuracao do Ambiente

### 1. Instalar Python

Baixe e instale o Python 3.10+ em [python.org](https://www.python.org/downloads/)

Verifique a instalacao:
```bash
python --version
# Python 3.10.x ou superior
```

### 2. Criar Ambiente Virtual

```bash
# Crie o ambiente virtual
python -m venv venv

# Ative (Linux/macOS)
source venv/bin/activate

# Ative (Windows)
venv\Scripts\activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 4. Instalar Navegadores do Playwright

```bash
playwright install
```

### 5. Verificar Instalacao

Execute o script de verificacao:

```bash
python modulo_01_introducao/verificar_instalacao.py
```

## Primeiro Exemplo: Hello Automation!

Veja os arquivos de exemplo nesta pasta para seus primeiros scripts de automacao:

- `verificar_instalacao.py` - Verifica se tudo esta instalado corretamente
- `hello_playwright.py` - Primeiro script com Playwright
- `hello_pyautogui.py` - Primeiro script com PyAutoGUI

## Proximo Modulo

Apos configurar seu ambiente, va para o [Modulo 02 - Playwright](../modulo_02_playwright/README.md).
