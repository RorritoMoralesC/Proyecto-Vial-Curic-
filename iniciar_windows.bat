@echo off
echo === Configurando Proyecto Seguridad Vial Curico (Django) ===
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations incidencias
python manage.py migrate
python manage.py seed_curico
echo.
echo === Servidor listo en http://127.0.0.1:8000/ ===
echo Usuario Admin: admin / admin1234
echo Usuario DOM:   inspector_dom / curico2026
python manage.py runserver
