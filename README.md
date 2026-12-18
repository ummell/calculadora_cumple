# Calcular Cumpleaños

Práctica 2 de Django · ADSO 36. El formulario compara la fecha de nacimiento con el día actual en Bogotá. Solo si coincide el día y el mes se muestran la edad, la cuenta regresiva hasta 0 y la felicitación. La aplicación no guarda nombres ni fechas de nacimiento.

## Ejecutar en Windows

Desde la carpeta que contiene `manage.py`, usa PowerShell y Python 3.11. Los comandos llaman al intérprete del entorno sin cambiar la política de ejecución de Windows.

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Si aún no tienes `.env`, créalo una sola vez a partir de la plantilla y genera una clave aleatoria:

```powershell
.\venv\Scripts\python.exe -c "from pathlib import Path; from secrets import token_urlsafe; f = Path('.env.example').read_text(encoding='utf-8'); open('.env', 'x', encoding='utf-8').write(f.replace('SECRET_KEY=', 'SECRET_KEY=' + token_urlsafe(56)))"
```

No publiques `.env`. La configuración de ejemplo usa `DEBUG=True` y hosts locales solo para desarrollo.

```powershell
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py check
.\venv\Scripts\python.exe manage.py test
.\venv\Scripts\python.exe manage.py runserver
```

Abre [la aplicación local](http://127.0.0.1:8000/). Para detener el servidor presiona Ctrl+C.

## Repetir las pruebas

1. Escribe un nombre y selecciona el día y mes de hoy con un año anterior. Comprueba el saludo, la edad y la lista hasta 0, seguidos de «¡Feliz cumpleaños!».
2. Cambia el día o el mes por otro válido. El único resultado debe ser «Buena suerte para la próxima.».
3. Selecciona mañana. El servidor debe rechazar la fecha y no mostrar una cuenta regresiva.

El 17/12/2026 se comprobaron en Chromium los casos 17/12/2006 (20 a 0) y 18/12/2006 (mensaje alternativo). Las cinco pruebas automáticas fijan esa fecha de referencia para que sean reproducibles cualquier día.

## Recorrido del código

- `config/settings.py`: lee el entorno, registra la aplicación y establece `America/Bogota`.
- `config/urls.py` y `cumpleanios/urls.py`: conectan la dirección raíz con la vista.
- `cumpleanios/views.py`: valida el POST, calcula los años cumplidos y crea la lista descendente.
- `cumpleanios/templates/cumpleanios/index.html`: presenta el formulario protegido con CSRF y los resultados. Los estilos locales funcionan sin CDN.
- `cumpleanios/tests.py`: verifica el comportamiento de las solicitudes HTTP y la validación.
