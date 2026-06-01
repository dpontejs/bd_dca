# Configuração MySQL para o Prontuário Ágil
# Copie este arquivo para o diretório prontuario_project/ do projeto Django
# e importe no settings.py substituindo a configuração DATABASES

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'clinica_db',
        'USER': 'root',
        'PASSWORD': 'root123',
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
        },
    }
}
