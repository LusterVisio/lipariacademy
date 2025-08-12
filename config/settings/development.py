# development setting

from .base import *

# Debug mode (should be True for development)
DEBUG = True

#allowed hosts
ALLOWED_HOSTS = ['*']


# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


STATICFILES_DIRS = [
    BASE_DIR/ "static", "./static/",
]
# STATICFILES_DIRS = [
#         os.path.join (BASE_DIR ,'construction/static')
#     ]
# # else:
# STATIC_ROOT = os.path.join(BASE_DIR,'static')

# STATIC_URL = 'static/'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'