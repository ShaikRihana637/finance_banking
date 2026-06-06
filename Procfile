web: cd financebank && gunicorn financebank.wsgi:application --bind 0.0.0.0:$PORT
release: cd financebank && python manage.py migrate
