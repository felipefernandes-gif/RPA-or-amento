from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import NoSuchElementException, TimeoutException
import time

# --- Configurações ---
# Caminho do ChromeDriver atualizado conforme sua especificação
CHROME_DRIVER_PATH = 'C:/Projetos PY/chromedriver-win64/chromedriver-win64/chromedriver.exe' # <--- CAMINHO ATUALIZADO!

# URL de login
LOGIN_URL = "https://tommasi.shiftcloud.com.br/main/auth/login?returnUrl=%2Fapp"

# Suas credenciais - SUBSTITUA AQUI!
USUARIO = "user2165"  # <--- ALtere aqui!
SENHA = "User2165"      # <--- ALtere aqui!

# XPaths fornecidos (mantidos como estão)
XPATH_USUARIO = '/html/body/app-root/app-base-auth/div/div/div[1]/div/div[2]/app-login/nz-card/div/form/nz-form-item[1]/nz-form-control/div/div/sn-input-with-icon/nz-input-group/input'
XPATH_SENHA = '/html/body/app-root/app-base-auth/div/div/div[1]/div/div[2]/app-login/nz-card/div/form/nz-form-item[2]/nz-form-control/div/div/nz-input-group/input'
XPATH_BOTAO_ENTRAR = '/html/body/app-root/app-base-auth/div/div/div[1]/div/div[2]/app-login/nz-card/div/form/nz-form-item[4]/nz-form-control/div/div/button'
XPATH_MENU_LATERAL = '/html/body/app-root/app-main/nz-layout/nz-sider/div/app-menu/app-container/div/div[1]/button'

# XPaths fornecidos (mantidos como estão)
XPATH_USUARIO = '/html/body/app-root/app-base-auth/div/div/div[1]/div/div[2]/app-login/nz-card/div/form/nz-form-item[1]/nz-form-control/div/div/sn-input-with-icon/nz-input-group/input'
XPATH_SENHA = '/html/body/app-root/app-base-auth/div/div/div[1]/div/div[2]/app-login/nz-card/div/form/nz-form-item[2]/nz-form-control/div/div/nz-input-group/input'
XPATH_BOTAO_ENTRAR = '/html/body/app-root/app-base-auth/div/div/div[1]/div/div[2]/app-login/nz-card/div/form/nz-form-item[4]/nz-form-control/div/div/button'
XPATH_MENU_LATERAL = '/html/body/app-root/app-main/nz-layout/nz-sider/div/app-menu/app-container/div/div[1]/button'

# XPath para a primeira opção do menu (mantido, verifique se está correta)
XPATH_OPCAO_1_MENU = '//*[@id="cdk-overlay-2"]/div/div[2]/div/div/div/div/div[2]/app-sub-menu-drawer-body/app-sub-menu-drawer-item[2]/div/a/span'

# XPath para a segunda opção do menu, usando a classe e o texto "Atendimento"
# Isso procurará por um elemento span com a classe especificada e o texto "Atendimento" (ignorando espaços em branco no início/fim).
XPATH_OPCAO_2_MENU = "//span[contains(@class, 'menu-drawer-item-title') and normalize-space(text())='Atendimento']"


def executar_rpa():
    # Inicializa o serviço do ChromeDriver
    service = Service(CHROME_DRIVER_PATH)
    driver = webdriver.Chrome(service=service)

    try:
        print("1. Acessando a URL de login...")
        driver.get(LOGIN_URL)
        time.sleep(3)  # Espera para a página carregar

        print("2. Inserindo usuário...")
        usuario_input = driver.find_element(By.XPATH, XPATH_USUARIO)
        usuario_input.send_keys(USUARIO)
        time.sleep(1)

        print("3. Inserindo senha...")
        senha_input = driver.find_element(By.XPATH, XPATH_SENHA)
        senha_input.send_keys(SENHA)
        time.sleep(1)

        print("4. Clicando no botão 'Entrar'...")
        botao_entrar = driver.find_element(By.XPATH, XPATH_BOTAO_ENTRAR)
        botao_entrar.click()
        time.sleep(5)  # Espera para o login processar e a próxima página carregar

        # Verificação básica de sucesso do login (opcional)
        if "app" in driver.current_url:
            print("Login realizado com sucesso! URL atual:", driver.current_url)
        else:
            print("Login falhou ou redirecionou para uma página inesperada.")
            print("URL atual:", driver.current_url)
            # driver.save_screenshot("login_falhou.png") # Descomente para tirar print em caso de falha de login
            return

        print("5. Clicando no menu lateral...")
        menu_lateral_btn = driver.find_element(By.XPATH, XPATH_MENU_LATERAL)
        menu_lateral_btn.click()
        time.sleep(3) # Espera o menu abrir (o overlay deve aparecer)

        print("6. Clicando na primeira opção do menu (provavelmente a que abre o submenu ou outra página)...")
        try:
            opcao_1_menu = driver.find_element(By.XPATH, XPATH_OPCAO_1_MENU)
            opcao_1_menu.click()
            time.sleep(3)
        except NoSuchElementException:
            print(f"Erro: Primeira opção do menu não encontrada com XPath: {XPATH_OPCAO_1_MENU}")
            print("Verifique se o XPath está correto ou se o elemento está visível/clicável.")
            return
        except TimeoutException:
            print("Erro de timeout ao tentar clicar na primeira opção do menu.")
            return

        print("7. Clicando na opção 'Atendimento' (do segundo menu/sub-menu)...")
        # Pode ser necessário um tempo maior para que o elemento "Atendimento" apareça e seja clicável
        try:
            # Recomenda-se um WebDriverWait aqui para maior robustez
            # from selenium.webdriver.support.ui import WebDriverWait
            # from selenium.webdriver.support import expected_conditions as EC
            # wait = WebDriverWait(driver, 10)
            # opcao_atendimento = wait.until(EC.element_to_be_clickable((By.XPATH, XPATH_OPCAO_2_MENU)))
            
            opcao_atendimento = driver.find_element(By.XPATH, XPATH_OPCAO_2_MENU)
            opcao_atendimento.click()
            time.sleep(5) # Espera para a ação ser processada
        except NoSuchElementException:
            print(f"Erro: Opção 'Atendimento' não encontrada com XPath: {XPATH_OPCAO_2_MENU}")
            print("Verifique se o elemento 'Atendimento' realmente aparece após o clique anterior e se o XPath está correto.")
            return
        except TimeoutException:
            print("Erro de timeout ao tentar clicar na opção 'Atendimento'.")
            return

        print("RPA concluído com sucesso!")

    except NoSuchElementException as e:
        print(f"Erro: Elemento não encontrado. Verifique o XPath ou o tempo de espera. Erro: {e}")
    except TimeoutException as e:
        print(f"Erro: Tempo limite excedido ao procurar um elemento. Erro: {e}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")
    finally:
        print("Fechando o navegador...")
        driver.quit()

if __name__ == "__main__":
    executar_rpa()