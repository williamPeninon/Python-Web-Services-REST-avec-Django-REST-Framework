import logging  # Module standard de journalisation
import time  # Module de mesure du temps

logger = logging.getLogger(__name__)  # Logger nommé d'après le module courant


class RequestLogMiddleware:  # Middleware maison mesurant la durée des requêtes
    """Middleware pédagogique : mesure et loggue la durée des requêtes API."""  # Docstring décrivant le rôle

    def __init__(self, get_response):  # Appelé une seule fois au démarrage du serveur
        self.get_response = get_response  # Stocke la fonction qui appelle la vue suivante dans la chaîne

    def __call__(self, request):  # Appelé à chaque requête entrante
        start = time.perf_counter()  # Chronomètre le début du traitement
        response = self.get_response(request)  # Laisse la vue traiter la requête et récupère la réponse
        duration_ms = (time.perf_counter() - start) * 1000  # Calcule la durée écoulée en millisecondes
        if request.path.startswith('/api/'):  # Ne journalise que les routes de l'API
            logger.info('%s %s -> %s %.2fms', request.method, request.path, response.status_code, duration_ms)  # Loggue méthode, chemin, statut et durée
            response['X-Request-Duration-ms'] = f'{duration_ms:.2f}'  # Ajoute la durée dans un en-tête de réponse
        return response  # Renvoie la réponse au client
