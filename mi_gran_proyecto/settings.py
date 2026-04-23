"""
Configuración de Django para el proyecto.
Este archivo contiene toda la configuración necesaria para que el framework funcione.
"""

from pathlib import Path

# --- Rutas del Proyecto ---
# BASE_DIR define la ruta raíz de tu proyecto en tu computadora.
# Se usa para encontrar archivos como la base de datos o carpetas de imágenes.
BASE_DIR = Path(__file__).resolve().parent.parent


# --- Configuración de Seguridad Rapida ---
# ADVERTENCIA: ¡Mantené esta clave en secreto en producción!
SECRET_KEY = 'django-insecure-9pahi%fwie(c6k$-^&hst05_7j7$3ld9h*2o5&0a0z@8t3j&48'

# DEBUG: Si está en True, Django mostrará errores detallados (ideal para desarrollo).
# En producción SIEMPRE debe estar en False.
DEBUG = True

# Direcciones IP o dominios desde donde se puede acceder al sitio.
ALLOWED_HOSTS = []


# --- Definición de Aplicaciones ---
# Aquí se registran los módulos de Django y las apps que vos crees.
INSTALLED_APPS = [
    'django.contrib.admin',        # Panel de administración prefabricado
    'django.contrib.auth',         # Manejo de usuarios y permisos
    'django.contrib.contenttypes', # Sistema de tipos de contenido
    'django.contrib.sessions',     # Manejo de sesiones (login)
    'django.contrib.messages',     # Mensajes informativos (ej: "Guardado con éxito")
    'django.contrib.staticfiles', 'web', # Manejo de archivos CSS, JS e imágenes
]

# --- Middleware ---
# Funciones que se ejecutan "en el medio" de cada petición (seguridad, sesiones, etc).
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Archivo central de rutas (URLs). 
# IMPORTANTE: Si cambiás el nombre de la carpeta, editá 'mi_gran_proyecto' aquí.
ROOT_URLCONF = 'mi_gran_proyecto.urls'

# --- Plantillas (Templates) ---
# Define cómo se procesan los archivos HTML.
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [], # Carpetas extras donde buscar archivos HTML
        'APP_DIRS': True, # Busca carpetas llamadas "templates" dentro de tus apps
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Punto de conexión para el servidor web.
# IMPORTANTE: Si cambiás el nombre de la carpeta, editá 'mi_gran_proyecto' aquí.
WSGI_APPLICATION = 'mi_gran_proyecto.wsgi.application'


# --- Base de Datos ---
# Por defecto Django usa SQLite3, que guarda todo en el archivo 'db.sqlite3' que ves en tu carpeta.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# --- Validación de Contraseñas ---
# Reglas automáticas para que los usuarios no usen contraseñas fáciles de hackear.
AUTH_PASSWORD_VALIDATORS = [
    { 'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator' },
    { 'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator' },
    { 'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator' },
    { 'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator' },
]


# --- Internacionalización ---
# Configura el idioma y la hora.
LANGUAGE_CODE = 'en-us' # Podés cambiarlo a 'es-ar' para español de Argentina

TIME_ZONE = 'UTC'      # Podés cambiarlo a 'America/Argentina/Buenos_Aires'

USE_I18N = True        # Permite traducción de textos

USE_TZ = True          # Uso de zonas horarias


# --- Archivos Estáticos ---
# Configuración para que Django encuentre tus estilos CSS y scripts JS.
STATIC_URL = 'static/'

# Valor por defecto para las claves primarias (IDs) de la base de datos.
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'