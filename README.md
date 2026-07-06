<img width="953" height="192" alt="Captura de pantalla 2026-07-06 014439" src="https://github.com/user-attachments/assets/b46b1aba-1ea4-49ce-b92b-bbfdb4d11b9b" />

# Proyecto Final QA Automation - by Carita Steven

## Proposito del proyecto

Este proyecto tiene como objetivo automatizar pruebas funcionales sobre la API publica **JSONPlaceholder** utilizando **Python**, **Pytest** y la librería **Requests**.

Las automatizaciones desarrolladas permiten validar:

* Obtencion de todos los posteos.
* Obtencion de un post especifico.
* Creación de un nuevo post.
* Validacion de codigos de respuesta HTTP.
* Validacion del contenido devuelto por la API.

---

# Estructura del proyecto

```plaintext
proyecto_final_carita/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
│
├── pages/
│   └── posts_api_page.py
│
├── tests/
│   └── test_posts.py
│
├── utils/
│   └── logger.py
│
├── logs/
│   └── execution.log
│
└── reports/
    └── report.html
```

---


# Instalacion de dependencias



### 1) Clonar el repositorio

```bash
git clone https://github.com/Steven-Carita/proyecto-final-automation-testing-steven-carita.git
```

### 2) Ingresar a la carpeta del proyecto

```bash
cd proyecto_final_carita
```

### 3) Instalar las dependencias

```bash
pip install -r requirements.txt
```

---



# Ejecucion de pruebas

### Ejecutar todas las pruebas

```bash
pytest tests/test_posts.py -v
```

### Ejecutar una prueba especifica

```bash
pytest tests/test_posts.py::test_get_one_posts -v
```

### Generar reporte HTML

```bash
pytest tests/test_posts.py -v --html=reports/report.html
```

---



# Casos automatizados


## Obtener un post

* Verificar que la respuesta sea HTTP 200.
* Validar que el ID del post recibido coincida con el solicitado.


## Obtener todos los posts

* Verificar que la respuesta sea HTTP 200.
* Validar que la respuesta sea una lista.
* Comprobar que la lista contenga elementos.


## Crear un post

* Enviar un nuevo post mediante una peticion POST.
* Verificar que la respuesta sea HTTP 201 (Created).

---


# Tecnologias utilizadas

* Python
* Pytest
* Requests
* Pytest-HTML
* Selenium 
* WebDriver Manager

---


# API utilizada para las pruebas

```text
https://jsonplaceholder.typicode.com/
```
