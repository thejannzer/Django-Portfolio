
# 1. Python-Basisimage
FROM python:3.12-slim

# 2. Arbeitsverzeichnis im Container
WORKDIR /app

# 3. Python-Einstellungen
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 4. Abhängigkeiten kopieren
COPY requirements.txt .

# 5. Abhängigkeiten installieren
RUN pip install --no-cache-dir -r requirements.txt

# 6. Django-Projekt kopieren
COPY . .

# 7. Port freigeben
EXPOSE 8000

# 8. Django starten
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
