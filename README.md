<div align="center">

# 🎂 Calcular Cumpleaños

**¿Hoy es tu cumpleaños? Esta app de Django lo comprueba y lo celebra con una cuenta regresiva.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![Pruebas](https://img.shields.io/badge/Pruebas-5%20autom%C3%A1ticas-2ea44f)
![Zona horaria](https://img.shields.io/badge/Zona%20horaria-America%2FBogot%C3%A1-orange)
![Práctica](https://img.shields.io/badge/Pr%C3%A1ctica%202-ADSO%2036-blue)

[Qué hace](#-qué-hace) · [Inicio rápido](#-inicio-rápido) · [Probarla](#-probarla-a-mano) · [Código](#-recorrido-del-código)

</div>

---

## ✨ Qué hace

Escribes tu nombre y tu fecha de nacimiento. La app la compara con **el día de hoy en Bogotá** y responde según el caso:

| Situación | Resultado |
|---|---|
| Coinciden el día y el mes | Saludo, edad, cuenta regresiva hasta 0 y «¡Feliz cumpleaños!» |
| No coinciden | «Buena suerte para la próxima.» |
| La fecha es futura | El servidor la rechaza y no muestra ninguna cuenta regresiva |

```mermaid
flowchart LR
    A[Formulario] --> B{¿Fecha futura?}
    B -- Sí --> C[Se rechaza]
    B -- No --> D{¿Mismo día y mes que hoy?}
    D -- Sí --> E[Edad + cuenta regresiva + felicitación]
    D -- No --> F[Buena suerte para la próxima]
```

> 🔒 **Privacidad:** la aplicación no guarda nombres ni fechas de nacimiento.

## 🚀 Inicio rápido

Requisitos: **Windows**, **PowerShell** y **Python 3.11**. Ejecuta todo desde la carpeta que contiene `manage.py`. Los comandos llaman al intérprete del entorno y no cambian la política de ejecución de Windows.

**1. Crea el entorno e instala las dependencias**

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

**2. Crea tu `.env`** (una sola vez, con una clave aleatoria)

```powershell
.\venv\Scripts\python.exe -c "from pathlib import Path; from secrets import token_urlsafe; f = Path('.env.example').read_text(encoding='utf-8'); open('.env', 'x', encoding='utf-8').write(f.replace('SECRET_KEY=', 'SECRET_KEY=' + token_urlsafe(56)))"
```

> ⚠️ No publiques `.env`. La configuración de ejemplo usa `DEBUG=True` y hosts locales, solo para desarrollo.

**3. Prepara y arranca**

```powershell
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py check
.\venv\Scripts\python.exe manage.py test
.\venv\Scripts\python.exe manage.py runserver
```

Abre **<http://127.0.0.1:8000/>**. Para detener el servidor presiona `Ctrl+C`.

## 🧪 Probarla a mano

| # | Qué haces | Qué debe pasar |
|---|---|---|
| 1 | Escribes un nombre y eliges el día y mes de hoy con un año anterior | Saludo, edad y lista hasta 0, seguidos de «¡Feliz cumpleaños!» |
| 2 | Cambias el día o el mes por otro válido | Solo aparece «Buena suerte para la próxima.» |
| 3 | Eliges mañana | El servidor rechaza la fecha y no muestra cuenta regresiva |

<details>
<summary>📋 Evidencia de la comprobación</summary>

<br>

El 17/12/2026 se comprobaron en Chromium los casos 17/12/2006 (20 a 0) y 18/12/2006 (mensaje alternativo).

Las cinco pruebas automáticas fijan esa fecha de referencia, así que dan el mismo resultado cualquier día.

</details>

## 🗺️ Recorrido del código

```text
.
├── manage.py
├── requirements.txt
├── .env.example
├── config/
│   ├── settings.py      # lee el entorno, registra la app, zona America/Bogota
│   └── urls.py          # conecta la raíz con la app
└── cumpleanios/
    ├── urls.py          # ruta de la vista
    ├── views.py         # valida el POST, calcula años y arma la lista descendente
    ├── tests.py         # pruebas de las solicitudes HTTP y la validación
    ├── templates/cumpleanios/index.html   # formulario con CSRF y resultados
    └── static/cumpleanios/estilos.css     # estilos locales, sin CDN
```

---

<div align="center">

Hecho por **Melissa Montoya** · ADSO 36 · Práctica 2 de Django

</div>
