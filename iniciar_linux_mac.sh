#!/usr/bin/env bash
set -e
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations incidencias
python manage.py migrate
python manage.py seed_curico
echo "Servidor listo en http://127.0.0.1:8000/"
python manage.py runserver
