import logging
import time

logger = logging.getLogger(__name__)


class RequestLogMiddleware:
    """Middleware pédagogique : mesure et loggue la durée des requêtes API."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.perf_counter()
        response = self.get_response(request)
        duration_ms = (time.perf_counter() - start) * 1000
        if request.path.startswith('/api/'):
            logger.info('%s %s -> %s %.2fms', request.method, request.path, response.status_code, duration_ms)
            response['X-Request-Duration-ms'] = f'{duration_ms:.2f}'
        return response
