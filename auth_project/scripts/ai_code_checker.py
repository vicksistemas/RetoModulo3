import subprocess

def run_ai_code_checker():
    print('Ejecutando análisis estático de código...')
    subprocess.run(['pylint', 'auth_module/'])
    print('Escaneo de dependencias...')
    subprocess.run(['pip', 'list'])

if __name__ == '__main__':
    run_ai_code_checker()
