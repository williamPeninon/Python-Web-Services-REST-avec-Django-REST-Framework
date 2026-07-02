FROM python:3.12-slim
# ^ Image de base : Python 3.12 en version allégée (slim)

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
# ^ PYTHONDONTWRITEBYTECODE : n'écrit pas les fichiers .pyc / PYTHONUNBUFFERED : logs affichés immédiatement

WORKDIR /app
# ^ Définit /app comme répertoire de travail par défaut

RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential libpq-dev \
    && rm -rf /var/lib/apt/lists/*
# ^ Installe les outils de compilation et les en-têtes PostgreSQL, puis nettoie le cache apt pour alléger l'image

COPY requirements.txt .
# ^ Copie d'abord la liste des dépendances (optimise le cache Docker)
RUN pip install --no-cache-dir -r requirements.txt
# ^ Installe les dépendances Python sans conserver le cache pip

COPY . .
# ^ Copie tout le code source du projet dans l'image
RUN python manage.py collectstatic --noinput || true
# ^ Collecte les fichiers statiques (|| true : n'échoue pas si l'étape n'aboutit pas)

EXPOSE 8000
# ^ Documente que le conteneur écoute sur le port 8000
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
# ^ Commande par défaut : lance gunicorn (serveur WSGI de production) avec 3 workers
