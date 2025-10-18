import subprocess

def run_quality_gate():
    print('Ejecutando pruebas de calidad y seguridad...')
    subprocess.run(['pytest', '--cov=auth_module', 'test/'])
    print('Análisis de dependencias...')
    subprocess.run(['pip', 'list', '--outdated'])

if __name__ == '__main__':
    run_quality_gate()
