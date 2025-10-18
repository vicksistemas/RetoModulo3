# auth_project

Este proyecto implementa un módulo de autenticación de usuarios seguro y escalable en Python, siguiendo buenas prácticas de arquitectura, seguridad y calidad.

## Estructura
- `auth_module/`: Módulos de validación, hash, JWT y rate limiting.
- `test/`: Pruebas unitarias y de integración.
- `scripts/`: Automatización de calidad y seguridad.

## Instalación
```bash
pip install -r requirements.txt
```

## Ejecución de pruebas
```bash
pytest --cov=auth_module test/
```

## Seguridad
- Validación de entradas con pydantic
- Hash seguro de contraseñas con bcrypt
- Manejo de sesiones y tokens JWT
- Rate limiting para prevenir ataques de fuerza bruta
- Pruebas automatizadas de seguridad y funcionalidad
