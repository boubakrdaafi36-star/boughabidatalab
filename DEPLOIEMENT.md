# Mise en ligne sur PythonAnywhere

Votre site sera à l'adresse : `https://VOTRE_USERNAME.pythonanywhere.com`

## 0. Personnaliser (sur votre ordinateur, avant l'envoi)
Ouvrez `core/site_config.py` et remplacez : nom de la marque, e-mail, numéro WhatsApp, lien LinkedIn.
Les services et prix se modifient dans `core/views.py` (liste `SERVICES`).

## 1. Envoyer le projet
1. Créez le compte PythonAnywhere avec le nom d'utilisateur choisi (ex. `atlasdatalab`).
2. Onglet **Files** → envoyez `atlasdatalab.zip` dans `/home/VOTRE_USERNAME/`.
3. Onglet **Consoles** → **Bash**, puis :

```bash
cd ~
unzip atlasdatalab.zip
cd atlasdatalab
mkvirtualenv --python=python3.12 siteenv
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

## 2. Créer l'application web
Onglet **Web** → **Add a new web app** → **Manual configuration** → **Python 3.12**.

Puis, sur la même page :
- **Source code** : `/home/VOTRE_USERNAME/atlasdatalab`
- **Virtualenv** : `/home/VOTRE_USERNAME/.virtualenvs/siteenv`
- **Static files** : URL `/static/` → Directory `/home/VOTRE_USERNAME/atlasdatalab/staticfiles`
- **Force HTTPS** : activé

## 3. Fichier WSGI
Cliquez sur le lien **WSGI configuration file**, effacez tout et collez :

```python
import os, sys

path = "/home/VOTRE_USERNAME/atlasdatalab"
if path not in sys.path:
    sys.path.insert(0, path)

os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
os.environ["DJANGO_SECRET_KEY"] = "COLLEZ_ICI_UNE_LONGUE_CLE_ALEATOIRE"

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Pour générer la clé, dans la console Bash :
```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

## 4. Lancer
Bouton vert **Reload** en haut de l'onglet Web. Ouvrez votre adresse.

## Recevoir les demandes de contact
Les messages du formulaire arrivent dans l'administration :
`https://VOTRE_USERNAME.pythonanywhere.com/gestion/`
Connectez-vous avec le compte créé par `createsuperuser`. Cochez « Traité » une fois la demande traitée.

## Mettre à jour le site plus tard
Modifiez les fichiers (onglet Files ou console), puis :
```bash
cd ~/atlasdatalab && workon siteenv
python manage.py collectstatic --noinput
```
et cliquez sur **Reload**.

## Tester en local (facultatif)
```bash
pip install -r requirements.txt
python manage.py migrate
DJANGO_DEBUG=1 python manage.py runserver
```
Sous Windows : `set DJANGO_DEBUG=1` puis `python manage.py runserver`.

## Nom de domaine propre (plus tard)
Le compte gratuit donne `username.pythonanywhere.com`. Pour `www.atlasdatalab.ma`, il faut un compte payant PythonAnywhere et un domaine acheté chez un registraire `.ma`.
