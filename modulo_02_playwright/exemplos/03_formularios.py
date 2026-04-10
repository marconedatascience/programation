"""
Modulo 02 - Exemplo 03: Preenchimento de Formularios
=====================================================
Aprenda a preencher formularios web automaticamente,
incluindo campos de texto, selects, checkboxes e radio buttons.

Execute: python modulo_02_playwright/exemplos/03_formularios.py
"""

from playwright.sync_api import sync_playwright


def formulario_basico():
    """Demonstra preenchimento de formulario basico."""
    print("=== Formulario Basico ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Criar pagina HTML com formulario
        page.set_content("""
        <html>
        <body>
            <h1>Formulario de Cadastro</h1>
            <form id="cadastro">
                <div>
                    <label for="nome">Nome:</label>
                    <input type="text" id="nome" name="nome">
                </div>
                <div>
                    <label for="email">E-mail:</label>
                    <input type="email" id="email" name="email">
                </div>
                <div>
                    <label for="senha">Senha:</label>
                    <input type="password" id="senha" name="senha">
                </div>
                <div>
                    <label for="telefone">Telefone:</label>
                    <input type="tel" id="telefone" name="telefone">
                </div>
                <div>
                    <label for="mensagem">Mensagem:</label>
                    <textarea id="mensagem" name="mensagem" rows="4"></textarea>
                </div>
                <button type="submit">Enviar</button>
            </form>
            <div id="resultado"></div>
            <script>
                document.getElementById('cadastro').addEventListener('submit', (e) => {
                    e.preventDefault();
                    const form = e.target;
                    const dados = new FormData(form);
                    let texto = 'Dados enviados: ';
                    dados.forEach((v, k) => texto += k + '=' + v + ', ');
                    document.getElementById('resultado').textContent = texto;
                });
            </script>
        </body>
        </html>
        """)

        # Preencher campos do formulario
        print("Preenchendo campos...")
        page.fill("#nome", "Marcone Silva")
        print("  Nome: Marcone Silva")

        page.fill("#email", "marcone@exemplo.com")
        print("  E-mail: marcone@exemplo.com")

        page.fill("#senha", "SenhaSegura123")
        print("  Senha: ********")

        page.fill("#telefone", "(11) 99999-0000")
        print("  Telefone: (11) 99999-0000")

        page.fill("#mensagem", "Olá! Este é um teste de automação com Playwright.")
        print("  Mensagem: Ola! Este e um teste de automacao...")

        # Enviar formulario
        print("\nEnviando formulario...")
        page.click('button[type="submit"]')

        # Verificar resultado
        resultado = page.inner_text("#resultado")
        print(f"Resultado: {resultado}")

        browser.close()


def formulario_avancado():
    """Demonstra preenchimento de formulario com selects, checkboxes e radios."""
    print("\n=== Formulario Avancado ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <body>
            <h1>Formulario Avancado</h1>
            <form id="avancado">
                <div>
                    <label for="estado">Estado:</label>
                    <select id="estado" name="estado">
                        <option value="">Selecione...</option>
                        <option value="SP">Sao Paulo</option>
                        <option value="RJ">Rio de Janeiro</option>
                        <option value="MG">Minas Gerais</option>
                        <option value="BA">Bahia</option>
                    </select>
                </div>
                <div>
                    <label>Interesses:</label><br>
                    <input type="checkbox" id="python" name="interesses" value="python">
                    <label for="python">Python</label><br>
                    <input type="checkbox" id="javascript"
                           name="interesses" value="javascript">
                    <label for="javascript">JavaScript</label><br>
                    <input type="checkbox" id="data" name="interesses" value="data">
                    <label for="data">Data Science</label>
                </div>
                <div>
                    <label>Nivel:</label><br>
                    <input type="radio" id="iniciante" name="nivel" value="iniciante">
                    <label for="iniciante">Iniciante</label><br>
                    <input type="radio" id="intermediario"
                           name="nivel" value="intermediario">
                    <label for="intermediario">Intermediario</label><br>
                    <input type="radio" id="avancado_radio"
                           name="nivel" value="avancado">
                    <label for="avancado_radio">Avancado</label>
                </div>
                <div>
                    <label for="data_nasc">Data de Nascimento:</label>
                    <input type="date" id="data_nasc" name="data_nasc">
                </div>
                <button type="submit">Cadastrar</button>
            </form>
        </body>
        </html>
        """)

        # Selecionar opcao no dropdown
        print("Selecionando estado...")
        page.select_option("#estado", "SP")
        print("  Estado: Sao Paulo")

        # Marcar checkboxes
        print("\nMarcando interesses...")
        page.check("#python")
        print("  [x] Python")
        page.check("#data")
        print("  [x] Data Science")

        # Verificar se checkbox esta marcado
        python_marcado = page.is_checked("#python")
        js_marcado = page.is_checked("#javascript")
        print(f"\n  Python marcado: {python_marcado}")
        print(f"  JavaScript marcado: {js_marcado}")

        # Selecionar radio button
        print("\nSelecionando nivel...")
        page.check("#intermediario")
        print("  Nivel: Intermediario")

        # Preencher data
        print("\nPreenchendo data...")
        page.fill("#data_nasc", "1990-05-15")
        print("  Data: 15/05/1990")

        # Desmarcar um checkbox
        print("\nDesmarcando Python...")
        page.uncheck("#python")
        python_marcado = page.is_checked("#python")
        print(f"  Python marcado: {python_marcado}")

        browser.close()
        print("\nFormulario avancado concluido!")


def limpar_e_digitar():
    """Demonstra como limpar campos e digitar caractere por caractere."""
    print("\n=== Limpar e Digitar ===\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.set_content("""
        <html>
        <body>
            <input type="text" id="campo" value="texto existente">
            <div id="eventos"></div>
            <script>
                const campo = document.getElementById('campo');
                const eventos = document.getElementById('eventos');
                campo.addEventListener('input', (e) => {
                    eventos.textContent = 'Valor atual: ' + e.target.value;
                });
            </script>
        </body>
        </html>
        """)

        # Limpar campo e preencher
        print("Campo original:")
        valor_original = page.input_value("#campo")
        print(f"  Valor: {valor_original}")

        print("\nLimpando e preenchendo com fill()...")
        page.fill("#campo", "Novo texto com fill")
        valor = page.input_value("#campo")
        print(f"  Valor: {valor}")

        # Usar type() para digitar caractere por caractere
        print("\nLimpando e digitando com type() (simula digitacao real)...")
        page.fill("#campo", "")  # Limpa o campo
        page.type("#campo", "Digitando devagar...", delay=50)
        valor = page.input_value("#campo")
        print(f"  Valor: {valor}")

        # Usar atalhos de teclado
        print("\nUsando atalhos de teclado...")
        page.click("#campo")
        page.keyboard.press("Control+a")  # Selecionar tudo
        page.keyboard.press("Delete")  # Deletar
        page.keyboard.type("Texto final")
        valor = page.input_value("#campo")
        print(f"  Valor: {valor}")

        browser.close()


if __name__ == "__main__":
    print("=" * 60)
    print("  EXEMPLO 03 - Preenchimento de Formularios")
    print("=" * 60)

    formulario_basico()
    formulario_avancado()
    limpar_e_digitar()

    print("\n" + "=" * 60)
    print("  Exemplo concluido!")
    print("=" * 60)
