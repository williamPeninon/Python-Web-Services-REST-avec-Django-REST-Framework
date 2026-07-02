from django.contrib import admin  # Module de l'interface d'administration Django
from django.urls import include, path  # include : inclure d'autres URLconf ; path : définir une route
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView  # Vues de la doc OpenAPI/Swagger/Redoc
from rest_framework.routers import DefaultRouter  # Routeur générant automatiquement les URLs d'un ViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView  # Vues JWT (obtenir/rafraîchir/vérifier)
from users.views import HealthCheckView, UserViewSet, RegisterView  # Nos vues personnalisées de l'app users

router = DefaultRouter()  # Instancie le routeur DRF
router.register(r'users', UserViewSet, basename='user')  # Enregistre le ViewSet users et génère les routes CRUD

urlpatterns = [  # Liste des routes de l'application
    path('admin/', admin.site.urls),  # Interface d'administration Django
    path('__debug__/', include('debug_toolbar.urls')),  # Routes de la debug toolbar
    path('api/health/', HealthCheckView.as_view(), name='health'),  # Endpoint de vérification de l'état du service
    path('api/auth/register/', RegisterView.as_view(), name='register'),  # Inscription d'un nouvel utilisateur
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),  # Obtention d'un couple de tokens JWT
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),  # Rafraîchissement du token d'accès
    path('api/auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),  # Vérification de la validité d'un token
    path('api/', include(router.urls)),  # Inclut toutes les routes générées par le routeur (CRUD users)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),  # Fichier schéma OpenAPI brut
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),  # Interface Swagger UI
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),  # Interface Redoc
]
