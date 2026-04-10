# Curso de Automacao com Playwright e PyAutoGUI

## Sobre o Curso

Este curso ensina como automatizar tarefas do dia a dia usando duas ferramentas poderosas do ecossistema Python:

- **Playwright**: Automacao de navegadores web (Chrome, Firefox, Safari)
- **PyAutoGUI**: Automacao de tarefas no desktop (mouse, teclado, capturas de tela)

## Requisitos

- Python 3.10 ou superior
- pip (gerenciador de pacotes do Python)
- Sistema operacional: Windows, macOS ou Linux

## Instalacao

```bash
# Clone o repositorio
git clone https://github.com/marconedatascience/programation.git
cd programation

# Crie um ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Instale as dependencias
pip install -r requirements.txt

# Instale os navegadores do Playwright
playwright install
```

## Estrutura do Curso

### Modulo 01 - Introducao e Configuracao
- [Introducao ao curso](modulo_01_introducao/README.md)
- O que e automacao?
- Quando usar Playwright vs PyAutoGUI
- Configuracao do ambiente de desenvolvimento

### Modulo 02 - Playwright: Automacao Web
- [Conteudo do modulo](modulo_02_playwright/README.md)
- Navegacao e interacao com paginas web
- Seletores CSS e XPath
- Preenchimento de formularios
- Web scraping
- Capturas de tela automaticas
- Testes automatizados

#### Exemplos Praticos:
- Login automatico em sites
- Extracao de dados de tabelas
- Download automatico de arquivos
- Monitoramento de precos
- Preenchimento automatico de formularios

### Modulo 03 - PyAutoGUI: Automacao Desktop
- [Conteudo do modulo](modulo_03_pyautogui/README.md)
- Controle do mouse e teclado
- Localizacao de elementos na tela
- Automacao de aplicativos desktop
- Capturas de tela e reconhecimento de imagem

#### Exemplos Praticos:
- Automacao de planilhas Excel
- Organizacao automatica de arquivos
- Envio automatico de mensagens
- Automacao de tarefas repetitivas no desktop

### Modulo 04 - Projetos Praticos do Dia a Dia
- [Conteudo do modulo](modulo_04_projetos_praticos/README.md)
- Projeto 01: Web Scraping de noticias
- Projeto 02: Preenchimento automatico de formularios web
- Projeto 03: Organizador automatico de arquivos no desktop
- Projeto 04: Gerador automatico de relatorios

## Tecnologias Utilizadas

| Tecnologia | Versao | Descricao |
|---|---|---|
| Python | 3.10+ | Linguagem de programacao |
| Playwright | 1.40+ | Automacao de navegadores |
| PyAutoGUI | 0.9.54+ | Automacao de desktop |
| Pillow | 10.0+ | Manipulacao de imagens |
| openpyxl | 3.1+ | Manipulacao de Excel |
| BeautifulSoup4 | 4.12+ | Parsing de HTML |
| requests | 2.31+ | Requisicoes HTTP |

## Como Usar Este Curso

1. Siga os modulos na ordem (01 -> 04)
2. Leia o README de cada modulo antes de comecar
3. Execute os exemplos no seu ambiente local
4. Tente modificar os exemplos para resolver seus proprios problemas
5. Complete os exercicios de cada modulo

## Contribuicoes

Contribuicoes sao bem-vindas! Sinta-se a vontade para:
- Abrir issues com duvidas ou sugestoes
- Enviar pull requests com melhorias
- Compartilhar seus projetos de automacao

## Licenca

Este projeto esta sob a licenca MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
