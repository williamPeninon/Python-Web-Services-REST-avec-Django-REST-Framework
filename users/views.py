from django.contrib.auth.models import User  # Modèle User natif de Django
from django.db.models import Q  # Objet Q permettant de combiner des conditions de filtrage (OR, AND)
from drf_spectacular.utils import extend_schema  # Décorateur pour documenter les endpoints dans OpenAPI
from rest_framework import status, viewsets  # status : codes HTTP ; viewsets : classes de vues CRUD
from rest_framework.decorators import action  # Décorateur pour ajouter des actions personnalisées à un ViewSet
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated  # Classes de permissions prêtes à l'emploi
from rest_framework.response import Response  # Objet réponse HTTP de DRF
from rest_framework.views import APIView  # Classe de base pour les vues API génériques
from .permissions import IsAdminOrSelfReadOnly  # Notre permission personnalisée admin/propriétaire
from .serializers import (  # Import de nos serializers de l'application
    ChangePasswordSerializer,  # Serializer pour le changement de mot de passe
    RegisterSerializer,  # Serializer pour l'inscription publique
    UserCreateSerializer,  # Serializer pour la création par un admin
    UserListSerializer,  # Serializer pour l'affichage/liste des utilisateurs
    UserUpdateSerializer,  # Serializer pour la mise à jour d'un utilisateur
)


class HealthCheckView(APIView):  # Vue simple pour vérifier que l'API répond
    permission_classes = [AllowAny]  # Accessible sans authentification

    def get(self, request):  # Traite les requêtes GET
        return Response({'status': 'ok', 'service': 'django-rest-users-training'})  # Renvoie l'état du service


class RegisterView(APIView):  # Vue d'inscription d'un nouvel utilisateur
    """Endpoint public pédagogique pour créer un compte utilisateur non-admin."""  # Docstring décrivant la vue
    permission_classes = [AllowAny]  # Accessible sans authentification (inscription publique)

    @extend_schema(  # Documente cet endpoint dans le schéma OpenAPI
        request=RegisterSerializer,  # Corps de requête attendu
        responses={201: UserListSerializer},  # Réponse en cas de succès (201 Created)
        auth=[],  # Indique qu'aucune authentification n'est requise
    )
    def post(self, request):  # Traite les requêtes POST (création de compte)
        serializer = RegisterSerializer(data=request.data)  # Instancie le serializer avec les données reçues
        serializer.is_valid(raise_exception=True)  # Valide les données, lève une erreur 400 si invalides
        user = serializer.save()  # Crée l'utilisateur en base
        return Response(UserListSerializer(user).data, status=status.HTTP_201_CREATED)  # Renvoie l'utilisateur créé


class UserViewSet(viewsets.ModelViewSet):  # ViewSet fournissant automatiquement les opérations CRUD sur les utilisateurs
    queryset = User.objects.all().order_by('-date_joined')  # Ensemble de base : tous les utilisateurs, triés par date d'inscription décroissante
    permission_classes = [IsAuthenticated, IsAdminOrSelfReadOnly]  # Il faut être authentifié + respecter la règle admin/propriétaire
    filterset_fields = ['is_active', 'is_staff']  # Champs filtrables via l'URL (?is_active=true)
    search_fields = ['username', 'email', 'first_name', 'last_name']  # Champs concernés par la recherche textuelle (?search=)
    ordering_fields = ['id', 'username', 'email', 'date_joined']  # Champs autorisés pour le tri (?ordering=)
    ordering = ['-date_joined']  # Tri par défaut appliqué

    def get_serializer_class(self):  # Choisit le serializer selon l'action en cours
        if self.action == 'create':  # Si l'on crée un utilisateur
            return UserCreateSerializer  # Utilise le serializer de création
        if self.action in ['update', 'partial_update']:  # Si l'on modifie un utilisateur
            return UserUpdateSerializer  # Utilise le serializer de mise à jour
        if self.action == 'change_password':  # Si l'on change le mot de passe
            return ChangePasswordSerializer  # Utilise le serializer de changement de mot de passe
        return UserListSerializer  # Sinon (lecture/liste) : serializer d'affichage

    def get_queryset(self):  # Filtre les résultats selon l'utilisateur connecté
        qs = super().get_queryset()  # Récupère le queryset de base
        if not self.request.user.is_staff:  # Si l'utilisateur n'est pas admin
            return qs.filter(pk=self.request.user.pk)  # Il ne voit que son propre profil
        query = self.request.query_params.get('q')  # Récupère le paramètre de recherche 'q' (réservé aux admins)
        if query:  # Si une recherche est fournie
            qs = qs.filter(Q(username__icontains=query) | Q(email__icontains=query))  # Filtre par username OU email contenant le terme
        return qs  # Renvoie le queryset filtré

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])  # Action GET /users/me/ (pas liée à un id précis)
    def me(self, request):  # Renvoie le profil de l'utilisateur connecté
        return Response(UserListSerializer(request.user).data)  # Sérialise et renvoie l'utilisateur courant

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated, IsAdminOrSelfReadOnly])  # Action POST /users/{id}/change_password/
    def change_password(self, request, pk=None):  # Change le mot de passe d'un utilisateur
        user = self.get_object()  # Récupère l'utilisateur ciblé (vérifie aussi les permissions objet)
        serializer = self.get_serializer(data=request.data)  # Instancie le serializer avec les données reçues
        serializer.is_valid(raise_exception=True)  # Valide les données, lève une 400 si invalides
        if not request.user.is_staff and not user.check_password(serializer.validated_data['old_password']):  # Un non-admin doit fournir l'ancien mot de passe correct
            return Response({'old_password': 'Ancien mot de passe incorrect.'}, status=status.HTTP_400_BAD_REQUEST)  # Erreur si l'ancien mdp est faux
        user.set_password(serializer.validated_data['new_password'])  # Définit et hache le nouveau mot de passe
        user.save(update_fields=['password'])  # Sauvegarde uniquement le champ mot de passe
        return Response({'detail': 'Mot de passe modifié avec succès.'})  # Confirme la réussite
