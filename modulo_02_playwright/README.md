# Modulo 02 - Playwright: Automacao Web

## Sobre Este Modulo

Neste modulo voce vai aprender a usar o Playwright para automatizar tarefas no navegador web. Vamos cobrir desde os conceitos basicos ate exemplos praticos do dia a dia.

## Conteudo

### Aulas Teoricas

1. **Como o Playwright funciona** - Arquitetura e comunicacao com navegadores
2. **Seletores** - CSS Selectors, XPath, texto e role
3. **Navegacao** - Abrir paginas, clicar em links, voltar/avancar
4. **Formularios** - Preencher campos, selecionar opcoes, enviar formularios
5. **Esperas** - Esperar elementos, esperar navegacao, timeouts
6. **Screenshots e PDF** - Capturar paginas e gerar PDFs

### Exemplos Praticos

| Arquivo | Descricao |
|---|---|
| `exemplos/01_navegacao_basica.py` | Navegar em sites, clicar em links |
| `exemplos/02_seletores.py` | Encontrar elementos na pagina |
| `exemplos/03_formularios.py` | Preencher e enviar formularios |
| `exemplos/04_web_scraping.py` | Extrair dados de paginas web |
| `exemplos/05_screenshots.py` | Capturar screenshots de paginas |
| `exemplos/06_login_automatico.py` | Login automatico em sites |
| `exemplos/07_download_arquivos.py` | Download automatico de arquivos |
| `exemplos/08_monitorar_precos.py` | Monitoramento de precos em e-commerce |

### Exercicios

| Arquivo | Descricao |
|---|---|
| `exercicios/exercicio_01.py` | Navegar e extrair titulos de paginas |
| `exercicios/exercicio_02.py` | Preencher formulario de contato |
| `exercicios/exercicio_03.py` | Extrair dados de tabela HTML |

## Conceitos Importantes

### Modos de Execucao

```python
# Modo headless (sem abrir navegador - mais rapido)
browser = p.chromium.launch(headless=True)

# Modo visual (abre o navegador - bom para debug)
browser = p.chromium.launch(headless=False)

# Modo lento (adiciona delay entre acoes - bom para demonstracoes)
browser = p.chromium.launch(headless=False, slow_mo=1000)
```

### Tipos de Seletores

```python
# CSS Selector
page.click("button.submit")
page.fill("#email", "usuario@email.com")

# Texto
page.click("text=Enviar")

# Role (acessibilidade)
page.click("role=button[name='Enviar']")

# XPath
page.click("xpath=//button[@type='submit']")
```

### Esperas Automaticas

O Playwright espera automaticamente por elementos antes de interagir. Voce tambem pode usar esperas explicitas:

```python
# Esperar elemento aparecer
page.wait_for_selector("#resultado")

# Esperar navegacao completar
page.wait_for_load_state("networkidle")

# Esperar com timeout customizado
page.wait_for_selector("#dados", timeout=10000)
```

## Proximo Modulo

Apos completar os exemplos e exercicios, va para o [Modulo 03 - PyAutoGUI](../modulo_03_pyautogui/README.md).
