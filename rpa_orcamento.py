import pyautogui
import time
import subprocess # Para abrir o navegador

##lembre-se de alterar o tamanho da janela do navegador para 1280x960 para melhor precisão das coordenadas

# --- Configurações ---
# Suas credenciais
USUARIO = "user2165"
SENHA = "User2165"

# UNIDADE DE COLETA
UNIDADE = "1080"

# FONTE PAGADORA
FONTE = "123"

# LISTA DE EXAMES A SEREM LANÇADOS (MUITO IMPORTANTE: PREENCHA AQUI!)
# Exemplo: EXAMES = ["EXAME001", "EXAME002", "EXAME003"]
EXAMES = [
    "TSH",
    "VITAB12",
    "VITD",
] # <--- Preencha sua lista de códigos de exames aqui!

#NOME DO PACIENTE
NOME_PACIENTE = "Felipe Augusto Pantano Fernandes"  # <--- Preencha o nome do paciente aqui!

# URL de login
LOGIN_URL = "https://tommasi.shiftcloud.com.br/main/auth/login?returnUrl=%2Fapp"

# --- Coordenadas e/ou Caminhos de Imagem (VOCÊ PRECISA DEFINIR ESTES!) ---
# Use pyautogui.mouseInfo() ou a ferramenta 'python -m pyautogui' para obter essas coordenadas.
# As coordenadas são (X, Y) na tela.
#Coordenadas para tela 1280x960. Ajuste conforme necessário.
COORD_X_USUARIO = 592
COORD_Y_USUARIO = 450

COORD_X_SENHA = 586
COORD_Y_SENHA = 550

COORD_X_BOTAO_ENTRAR = 630
COORD_Y_BOTAO_ENTRAR = 664

COORD_X_MENU_LATERAL = 28
COORD_Y_MENU_LATERAL = 214

# Para as opções de menu, você pode usar coordenadas ou localizar por imagem.
# Se usar imagem, tire um printscreen da opção do menu e salve como .png.
# Exemplo: 'primeira_opcao_menu.png', 'opcao_atendimento.png'
# Se usar coordenadas, ajuste-as para o local da sua tela.
# Lembre-se que as coordenadas podem mudar se a janela do navegador mudar de tamanho ou posição.
# As imagens são mais robustas para posição, mas sensíveis a pequenas mudanças visuais.

# OPÇÃO A: Usar IMAGENS para clicar nos itens de menu
# CAMINHO_IMAGEM_OPCAO_1_MENU = 'caminho/para/sua/imagem_opcao_1.png' # <--- Opcional: Caminho para a imagem da primeira opção
# CAMINHO_IMAGEM_OPCAO_ATENDIMENTO = 'caminho/para/sua/imagem_atendimento.png' # <--- Opcional: Caminho para a imagem da opção 'Atendimento'

# OPÇÃO B: Usar COORDENADAS para clicar nos itens de menu (mais simples, mas menos robusto)
COORD_X_OPCAO_1_MENU = 113
COORD_Y_OPCAO_1_MENU = 320

COORD_X_OPCAO_ATENDIMENTO = 148
COORD_Y_OPCAO_ATENDIMENTO = 516

COORD_X_UNIDADE = 574
COORD_Y_UNIDADE = 257

COORD_X_UNIDADE_ESCOLHA = 622
COORD_Y_UNIDADE_ESCOLHA = 323

COORD_X_FONTE = 234
COORD_Y_FONTE = 289

COORD_X_FONTE_ESCOLHA = 308
COORD_Y_FONTE_ESCOLHA = 356

# Coordenadas do campo onde os exames são lançados
COORD_X_EXAME = 941 # <--- Ajuste esta coordenada X se necessário
COORD_Y_EXAME = 289  # <--- Ajuste esta coordenada Y se necessário

# --- NOVO ORÇAMENTO ---
COORD_X_NOVO_ORCAMENTO = 240 # Coordenada X do botão para fechar o pop-up
COORD_Y_NOVO_ORCAMENTO = 216  # Coordenada Y do botão para fechar o pop-up

# --- DADOS PACIENTE ---
COORD_X_ORCAMENTO = 359 # Coordenada X do botão para fechar o pop-up
COORD_Y_ORCAMENTO = 478  # Coordenada Y do botão para fechar o pop-up
# --- DADOS PACIENTE ---
COORD_X_SEM_CADASTRO = 439 # Coordenada X do botão para fechar o pop-up
COORD_Y_SEM_CADASTRO = 557  # Coordenada Y do botão para fechar o pop-up
# --- DADOS PACIENTE ---
COORD_X_NOME = 328 # Coordenada X do botão para fechar o pop-up
COORD_Y_NOME = 556  # Coordenada Y do botão para fechar o pop-up

# --- SALVAR ORÇAMENTO ---
#COORD_X_SALVAR = 2179 # Coordenada X do botão para fechar o pop-up
#COORD_Y_SALVAR = 213  # Coordenada Y do botão para fechar o pop-up

def executar_rpa_pyautogui():
    try:
        # 0. Garante que o pyautogui não falhe rapidamente se não encontrar uma imagem
        pyautogui.FAILSAFE = True # Move o mouse para o canto superior esquerdo para parar o script

        print("1. Abrindo o navegador e acessando a URL de login...")
        # Abre o Chrome (ou seu navegador padrão) com a URL
        subprocess.Popen(['start', 'chrome', LOGIN_URL], shell=True)
        time.sleep(5)  # Dê tempo para o navegador abrir e a página carregar

        # Opcional: Maximizar a janela para maior consistência
        # pyautogui.hotkey('win', 'up') # Pressione Win + Seta para cima para maximizar no Windows
        # time.sleep(1)

        print("2. Clicando no campo de usuário e digitando...")
        pyautogui.click(COORD_X_USUARIO, COORD_Y_USUARIO, clicks=3) # Clique duplo para garantir o foco e selecionar
        pyautogui.write(USUARIO)
        time.sleep(1)

        print("3. Clicando no campo de senha e digitando...")
        pyautogui.click(COORD_X_SENHA, COORD_Y_SENHA, clicks=3) # Clique duplo para garantir o foco e selecionar
        pyautogui.write(SENHA)
        time.sleep(1)

        print("4. Clicando no botão 'Entrar'...")
        pyautogui.click(COORD_X_BOTAO_ENTRAR, COORD_Y_BOTAO_ENTRAR)
        time.sleep(5) # Dê tempo para o login processar e a próxima página carregar

        print("5. Clicando no botão/ícone do menu lateral...")
        pyautogui.click(COORD_X_MENU_LATERAL, COORD_Y_MENU_LATERAL)
        time.sleep(3) # Dê tempo para o menu abrir

        print("6. Clicando na primeira opção do menu...")
        pyautogui.click(COORD_X_OPCAO_1_MENU, COORD_Y_OPCAO_1_MENU)
        time.sleep(3) # Dê tempo para a ação ser processada

        print("7. Clicando na opção 'Atendimento'...")
        pyautogui.click(COORD_X_OPCAO_ATENDIMENTO, COORD_Y_OPCAO_ATENDIMENTO)
        time.sleep(5) # Dê tempo para a ação ser processada
        
        print("8. Preenchendo 'UNIDADE'...")
        pyautogui.click(COORD_X_UNIDADE, COORD_Y_UNIDADE, clicks=3) # Triplo clique para selecionar todo o campo
        pyautogui.write(UNIDADE)
        time.sleep(1)
        # Assumindo que após digitar, um clique fora ou ENTER seja necessário
        pyautogui.click(COORD_X_UNIDADE_ESCOLHA, COORD_Y_UNIDADE_ESCOLHA)
        time.sleep(3) # Tempo para a seleção ser processada
        
        print("9. Preenchendo 'FONTE'...")
        pyautogui.click(COORD_X_FONTE, COORD_Y_FONTE, clicks=3) # Triplo clique para selecionar todo o campo
        pyautogui.write(FONTE)
        time.sleep(1)
        # Assumindo que após digitar, um clique fora ou ENTER seja necessário
        pyautogui.click(COORD_X_FONTE_ESCOLHA, COORD_Y_FONTE_ESCOLHA)
        time.sleep(3) # Tempo para a seleção ser processada
        
        print("10. Lançando os códigos de Exames...")
        for i, exame_codigo in enumerate(EXAMES):
            print(f"   Lançando exame {i+1}/{len(EXAMES)}: {exame_codigo}")
                # Clica no campo de exame. Um triplo clique é bom para selecionar e sobrescrever qualquer coisa
            pyautogui.click(COORD_X_EXAME, COORD_Y_EXAME, clicks=3)
            time.sleep(0.5) # Pequena pausa para garantir o clique
                    
                    # Digita o código do exame
            pyautogui.write(exame_codigo)
            time.sleep(1) # Tempo para o sistema processar a digitação

                    # Assumindo que pressionar Enter após digitar o exame o adiciona à lista ou confirma
                    # ou Tab para mover para o próximo campo/confirmação
            pyautogui.press('enter') # ou pyautogui.press('tab') - experimente qual funciona melhor
            time.sleep(2) # Tempo para o sistema adicionar o exame e/ou se preparar para o próximo


        print("11. Preenchendo 'SALVA ORÇAMENTO'...")
        pyautogui.click(COORD_X_NOVO_ORCAMENTO, COORD_Y_NOVO_ORCAMENTO ) # Triplo clique para selecionar todo o campo
        time.sleep(1)
        
        pyautogui.click(COORD_X_ORCAMENTO, COORD_Y_ORCAMENTO)
        time.sleep(3) # Tempo para a seleção ser processada
        
        pyautogui.click(COORD_X_SEM_CADASTRO, COORD_Y_SEM_CADASTRO)
        time.sleep(3) # Tempo para a seleção ser processada

        pyautogui.click(COORD_X_NOME, COORD_Y_NOME, clicks=3) # Triplo clique para selecionar todo o campo
        time.sleep(1)
        pyautogui.write(NOME_PACIENTE)
        time.sleep(3) # Tempo para a seleção ser processada
        
        #pyautogui.click(COORD_X_SALVAR, COORD_Y_SALVAR)
        #time.sleep(3) # Tempo para a seleção ser processada
            
        print("Todos os exames foram lançados!")
        print("RPA concluído com sucesso!")


    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")
        # Opcional: Salvar uma captura de tela em caso de erro
        # pyautogui.screenshot(f"erro_rpa_{time.time()}.png")

if __name__ == "__main__":
    # Pequena pausa antes de iniciar para você poder focar na tela e garantir o foco
    time.sleep(2)
    # Abre o navegador e executa o RPA
    executar_rpa_pyautogui()