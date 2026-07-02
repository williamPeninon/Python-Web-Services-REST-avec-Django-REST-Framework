from rest_framework.views import exception_handler  # Gestionnaire d'exceptions par défaut de DRF


def custom_exception_handler(exc, context):  # Gestionnaire d'erreurs personnalisé (référencé dans les settings)
    response = exception_handler(exc, context)  # Laisse DRF construire la réponse d'erreur standard
    if response is not None:  # Si DRF a bien géré l'exception (erreur connue)
        response.data = {  # On reformate le corps de la réponse d'erreur
            'success': False,  # Indique explicitement l'échec
            'status_code': response.status_code,  # Rappelle le code HTTP
            'error': response.data,  # Contient le détail original de l'erreur
        }
    return response  # Renvoie la réponse (ou None si exception non gérée -> erreur 500)
