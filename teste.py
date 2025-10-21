import os

# COLOQUE O SEU CHROME_DRIVER_PATH AQUI, EXATAMENTE COMO ESTÁ NO SEU R_RPA.PY
CHROME_DRIVER_PATH = ' C:/Projetos PY/RPA - Shift/.venv/Scripts/python.exe" "c:/Projetos PY/RPA - Shift/rpa_tommasi.py'

if os.path.exists(CHROME_DRIVER_PATH):
    print(f"O arquivo existe em: {CHROME_DRIVER_PATH}")
    if os.path.isfile(CHROME_DRIVER_PATH):
        print("É um arquivo válido.")
        if os.access(CHROME_DRIVER_PATH, os.R_OK):
            print("O Python tem permissão de leitura.")
            if os.access(CHROME_DRIVER_PATH, os.X_OK):
                print("O Python tem permissão de execução.")
            else:
                print("ATENÇÃO: O Python NÃO tem permissão de execução para este arquivo.")
        else:
            print("ATENÇÃO: O Python NÃO tem permissão de leitura para este arquivo.")
    else:
        print("ATENÇÃO: O caminho existe, mas NÃO é um arquivo (é uma pasta ou outro tipo de entrada).")
else:
    print("ERRO: O arquivo NÃO existe no caminho especificado. Verifique o caminho digitado.")