import os
import asyncio
from playwright.async_api import async_playwright, expect

# --- Configurações (Melhorar para Cloud com Variáveis de Ambiente) ---
# Em um ambiente de nuvem, é altamente recomendado usar variáveis de ambiente
# para credenciais e dados sensíveis, em vez de codificá-los diretamente.
# Exemplo de como definir em Linux/macOS antes de rodar o script:
# export RPA_USUARIO="user2165"
# export RPA_SENHA="User2165"
# export RPA_UNIDADE="1080"
# export RPA_FONTE="123"
# export RPA_NOME_PACIENTE="Felipe Augusto Pantano Fernandes"

USUARIO = os.environ.get("RPA_USUARIO", "user2165") # Valor padrão para desenvolvimento/teste local
SENHA = os.environ.get("RPA_SENHA", "User2165")     # Valor padrão

UNIDADE = os.environ.get("RPA_UNIDADE", "1080")
FONTE = os.environ.get("RPA_FONTE", "123")

NOME_PACIENTE = os.environ.get("RPA_NOME_PACIENTE", "Felipe Augusto Pantano Fernandes")

EXAMES = [
    "TSH",
    "VITAB12",
    "VITD",
]

LOGIN_URL = "https://tommasi.shiftcloud.com.br/main/auth/login?returnUrl=%2Fapp"

# --- Seletores da Aplicação (Substituem as Coordenadas - CRÍTICO AJUSTAR!) ---
# ESTES SÃO EXEMPLOS. VOCÊ DEVE VERIFICAR E AJUSTAR ESTES SELETORES
# USANDO AS FERRAMENTAS DE DESENVOLVEDOR DO SEU NAVEGADOR!

# Seletores da página de Login
# Exemplo: input com placeholder 'Nome de usuário' ou 'Email'
SELECTOR_USUARIO = 'input[formcontrolname="user"]' # ou 'input[placeholder="Escreva seu usuário"]'
SELECTOR_SENHA = 'input[formcontrolname="password"]' # ou 'input[placeholder="Senha"]'
SELECTOR_BOTAO_ENTRAR = 'button.ant-btn ng-tns-c630436078-2 ant-btn-primary ant-btn-lg ant-btn-block' # Exemplo de seletor CSS para o botão de Entrar

# Seletores do Menu (após login)
SELECTOR_MENU_LATERAL = 'button[nztype="primary"]' # Exemplo de botão que abre o menu lateral
SELECTOR_OPCAO_1_MENU = "//span[normalize-space(text())='Atendimento']" # Exemplo: busca por texto visível
SELECTOR_OPCAO_ATENDIMENTO = "//span[normalize-space(text())='Consulta de informações / orçamento']" # Exemplo: busca por texto visível

# Seletores dos Campos na Tela de Atendimento
SELECTOR_CAMPO_UNIDADE = '#input_118' 
# Se após digitar, aparece uma sugestão que precisa ser clicada, ajuste este seletor
# Exemplo: //nz-option-item//div[normalize-space(text())='1080'] (se 1080 for o texto da opção)
# Para este cenário, o `page.press('Enter')` após o `fill` muitas vezes já resolve.

SELECTOR_CAMPO_FONTE = 'input[placeholder*="fonte pagadora"]' # Input cujo placeholder contém "fonte pagadora"

SELECTOR_CAMPO_EXAME = 'input[placeholder*="Adicionar exame"]' # Input cujo placeholder contém "Adicionar exame"

# --- Seletores para as Novas Ações (NOVO ORÇAMENTO, DADOS PACIENTE, ETC.) ---
SELECTOR_NOVO_ORCAMENTO = "//button[normalize-space(text())='Novo Orçamento']" # Exemplo: botão com este texto
SELECTOR_ORCAMENTO_OPTION = "//a[normalize-space(text())='Orçamento']" # Exemplo: link com este texto
SELECTOR_SEM_CADASTRO = "//button[normalize-space(text())='Sem Cadastro']" # Exemplo: botão 'Sem Cadastro'
SELECTOR_NOME_PACIENTE = 'input[placeholder*="Nome completo"]' # Input cujo placeholder contém "Nome completo"

# Seletor do Botão "Salvar Orçamento" (mantido como exemplo, descomente e ajuste se necessário)
SELECTOR_SALVAR_ORCAMENTO = "//button[normalize-space(text())='Salvar Orçamento']"

# Seletor do Pop-up de Erro (para verificar a presença do pop-up)
# Geralmente um botão de 'OK' ou 'Fechar' dentro do modal de erro.
SELECTOR_BOTAO_POPUP_ERRO = "//button[normalize-space(text())='OK']" # Exemplo: botão 'OK' em um modal

async def executar_rpa_playwright():
    # async_playwright() inicializa o Playwright.
    # `headless=True` é o padrão e essencial para execução em nuvem.
    async with async_playwright() as p:
        # Lança um navegador Chromium. Outras opções: p.firefox, p.webkit
        browser = await p.chromium.launch(headless=True) # Mantenha headless=True para cloud
        page = await browser.new_page()

        try:
            print("1. Abrindo o navegador (headless) e acessando a URL de login...")
            await page.goto(LOGIN_URL)
            await page.wait_for_url(LOGIN_URL) # Espera a URL carregar

            print("2. Preenchendo campo de usuário...")
            # `fill` preenche o campo. Ele limpa o conteúdo existente automaticamente.
            await page.fill(SELECTOR_USUARIO, USUARIO)

            print("3. Preenchendo campo de senha...")
            await page.fill(SELECTOR_SENHA, SENHA)

            print("4. Clicando no botão 'Entrar'...")
            await page.click(SELECTOR_BOTAO_ENTRAR)
            # Espera a navegação para a página '/app' após o login bem-sucedido
            await page.wait_for_url(lambda url: "/app" in url.path, timeout=15000)
            print("Login realizado com sucesso! URL atual:", page.url)

            print("5. Clicando no botão/ícone do menu lateral...")
            await page.click(SELECTOR_MENU_LATERAL)
            # O Playwright espera automaticamente o elemento se tornar clicável.
            # No entanto, para menus que se expandem, pode ser bom esperar o próximo elemento visível.
            await page.wait_for_selector(SELECTOR_OPCAO_1_MENU, state='visible')


            print("6. Clicando na primeira opção do menu (Orçamento)...")
            await page.click(SELECTOR_OPCAO_1_MENU)
            await page.wait_for_selector(SELECTOR_OPCAO_ATENDIMENTO, state='visible')


            print("7. Clicando na opção 'Atendimento'...")
            await page.click(SELECTOR_OPCAO_ATENDIMENTO)
            # Espera que um elemento da página de Atendimento esteja visível, para garantir o carregamento
            await page.wait_for_selector(SELECTOR_CAMPO_UNIDADE, state='visible')

            print("8. Preenchendo 'UNIDADE'...")
            await page.fill(SELECTOR_CAMPO_UNIDADE, UNIDADE)
            # Simula o pressionar de Enter após digitar, comum para ativar autocompletar
            await page.press(SELECTOR_CAMPO_UNIDADE, "Enter")
            # Uma pequena pausa para o sistema processar a seleção, se necessário
            await asyncio.sleep(1)

            print("9. Preenchendo 'FONTE'...")
            await page.fill(SELECTOR_CAMPO_FONTE, FONTE)
            await page.press(SELECTOR_CAMPO_FONTE, "Enter")
            await asyncio.sleep(1)

            print("10. Lançando os códigos de Exames...")
            for i, exame_codigo in enumerate(EXAMES):
                print(f"   Lançando exame {i+1}/{len(EXAMES)}: {exame_codigo}")

                await page.fill(SELECTOR_CAMPO_EXAME, exame_codigo)
                await page.press(SELECTOR_CAMPO_EXAME, "Enter") # Pressiona Enter para adicionar o exame

                # --- VERIFICAÇÃO DE POP-UP (com Playwright) ---
                # Verifica se o elemento do botão de fechar pop-up está visível
                # `timeout` define quanto tempo o Playwright espera para o elemento aparecer.
                if await page.is_visible(SELECTOR_BOTAO_POPUP_ERRO, timeout=5000): # Espera até 5 segundos
                    print(f"   Pop-up detectado para o exame {exame_codigo}! Clicando para fechar...")
                    await page.click(SELECTOR_BOTAO_POPUP_ERRO)
                    # Espera o pop-up desaparecer antes de continuar
                    await page.wait_for_selector(SELECTOR_BOTAO_POPUP_ERRO, state='hidden', timeout=5000)
                else:
                    print("   Pop-up não detectado. Prosseguindo...")

                await asyncio.sleep(0.5) # Pequena pausa entre exames

            print("11. Iniciando 'Novo Orçamento'...")
            await page.click(SELECTOR_NOVO_ORCAMENTO)
            await asyncio.sleep(1) # Pequena pausa após o clique, se necessário

            print("12. Selecionando opção 'Orçamento' (seletor duplicado? Verifique!)...")
            await page.click(SELECTOR_ORCAMENTO_OPTION)
            await asyncio.sleep(3) # Tempo para a tela carregar

            print("13. Clicando em 'Sem Cadastro'...")
            await page.click(SELECTOR_SEM_CADASTRO)
            await page.wait_for_selector(SELECTOR_NOME_PACIENTE, state='visible') # Espera o campo de nome aparecer

            print("14. Preenchendo Nome do Paciente...")
            await page.fill(SELECTOR_NOME_PACIENTE, NOME_PACIENTE)
            await asyncio.sleep(3) # Tempo para a digitação ser processada (ou para um evento de blur/mudança)

            # --- SALVAR ORÇAMENTO (Descomente e ajuste se necessário) ---
            # print("15. Clicando em 'Salvar Orçamento'...")
            # await page.click(SELECTOR_SALVAR_ORCAMENTO)
            # await asyncio.sleep(5) # Tempo para o salvamento e redirecionamento

            print("RPA concluído com sucesso!")

        except Exception as e:
            print(f"Ocorreu um erro inesperado: {e}")
            # Em ambientes de nuvem, é útil tirar um screenshot em caso de erro para depuração
            # await page.screenshot(path="erro_rpa_playwright.png")
        finally:
            print("Fechando o navegador...")
            await browser.close()

if __name__ == "__main__":
    # Executa a função assíncrona principal
    asyncio.run(executar_rpa_playwright())