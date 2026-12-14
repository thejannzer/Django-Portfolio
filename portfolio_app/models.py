from django.db import models
from datetime import date

# Create your models here. 

# Daten entweder mit SQL über sb.sqlite3 im Terminal verwalten, oder auf dem admin-Interface

class PortfolioItem(models.Model): #erbt von Model
    created_at = models.DateField(default=date.today)
    name = models.CharField(max_length=200)
    done = models.BooleanField(default=False)

    # jetzt umwandeln in SQL (db.sqlit3) mit python3 manage.py makemigrations
    # danach wurde neue Datei erstellt in migrations 
    # danach python3 manage.py migrate
    # schaue nach in db.sqlite3


