from django.contrib.auth.models import User  # Modèle User natif de Django
from django.contrib.auth.password_validation import validate_password  # Valide la robustesse d'un mot de passe
from rest_framework import serializers  # Module des serializers de DRF


class UserListSerializer(serializers.ModelSerializer):  # Serializer pour afficher les utilisateurs
    full_name = serializers.SerializerMethodField()  # Champ calculé dynamiquement (voir get_full_name)

    class Meta:  # Métadonnées de configuration du serializer
        model = User  # Modèle sérialisé
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'full_name', 'is_active', 'is_staff', 'date_joined']  # Champs exposés
        read_only_fields = ['id', 'date_joined', 'full_name']  # Champs non modifiables

    def get_full_name(self, obj):  # Calcule la valeur du champ full_name
        return obj.get_full_name()  # Renvoie le nom complet (prénom + nom)


class RegisterSerializer(serializers.ModelSerializer):  # Serializer d'inscription publique
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])  # Mot de passe en écriture seule, validé
    password_confirm = serializers.CharField(write_only=True, required=True)  # Confirmation du mot de passe

    class Meta:  # Métadonnées de configuration du serializer
        model = User  # Modèle sérialisé
        fields = ['username', 'email', 'first_name', 'last_name', 'password', 'password_confirm']  # Champs acceptés à l'inscription

    def validate(self, attrs):  # Validation globale portant sur plusieurs champs
        if attrs['password'] != attrs['password_confirm']:  # Vérifie la concordance des deux mots de passe
            raise serializers.ValidationError({'password_confirm': 'Les mots de passe ne correspondent pas.'})  # Erreur si différents
        return attrs  # Renvoie les données validées

    def validate_email(self, value):  # Validation spécifique au champ email
        if value and User.objects.filter(email__iexact=value).exists():  # Vérifie l'unicité de l'email (insensible à la casse)
            raise serializers.ValidationError('Cette adresse email est déjà utilisée.')  # Erreur si l'email existe déjà
        return value  # Renvoie l'email validé

    def create(self, validated_data):  # Crée l'utilisateur à partir des données validées
        validated_data.pop('password_confirm')  # Retire la confirmation (non stockée en base)
        password = validated_data.pop('password')  # Extrait le mot de passe pour le hacher séparément
        user = User(is_staff=False, **validated_data)  # Instancie un utilisateur non-admin
        user.set_password(password)  # Hache et définit le mot de passe
        user.save()  # Enregistre l'utilisateur en base
        return user  # Renvoie l'utilisateur créé


class UserCreateSerializer(serializers.ModelSerializer):  # Serializer de création réservé aux admins
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])  # Mot de passe en écriture seule, validé
    password_confirm = serializers.CharField(write_only=True, required=True)  # Confirmation du mot de passe

    class Meta:  # Métadonnées de configuration du serializer
        model = User  # Modèle sérialisé
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'password', 'password_confirm', 'is_active', 'is_staff']  # Champs gérables par un admin
        read_only_fields = ['id']  # L'id est en lecture seule

    def validate(self, attrs):  # Validation globale portant sur plusieurs champs
        if attrs['password'] != attrs['password_confirm']:  # Vérifie la concordance des deux mots de passe
            raise serializers.ValidationError({'password_confirm': 'Les mots de passe ne correspondent pas.'})  # Erreur si différents
        return attrs  # Renvoie les données validées

    def validate_email(self, value):  # Validation spécifique au champ email
        if value and User.objects.filter(email__iexact=value).exists():  # Vérifie l'unicité de l'email (insensible à la casse)
            raise serializers.ValidationError('Cette adresse email est déjà utilisée.')  # Erreur si l'email existe déjà
        return value  # Renvoie l'email validé

    def create(self, validated_data):  # Crée l'utilisateur à partir des données validées
        validated_data.pop('password_confirm')  # Retire la confirmation (non stockée en base)
        password = validated_data.pop('password')  # Extrait le mot de passe pour le hacher séparément
        user = User(**validated_data)  # Instancie l'utilisateur (peut être admin selon is_staff)
        user.set_password(password)  # Hache et définit le mot de passe
        user.save()  # Enregistre l'utilisateur en base
        return user  # Renvoie l'utilisateur créé


class UserUpdateSerializer(serializers.ModelSerializer):  # Serializer de mise à jour d'un utilisateur
    class Meta:  # Métadonnées de configuration du serializer
        model = User  # Modèle sérialisé
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'is_active', 'is_staff']  # Champs modifiables
        read_only_fields = ['id', 'username']  # id et username ne sont pas modifiables

    def validate_email(self, value):  # Validation spécifique au champ email
        qs = User.objects.filter(email__iexact=value)  # Cherche les utilisateurs ayant cet email
        if self.instance:  # Si on modifie un utilisateur existant
            qs = qs.exclude(pk=self.instance.pk)  # On exclut l'utilisateur courant de la vérification d'unicité
        if value and qs.exists():  # Si un autre utilisateur possède déjà cet email
            raise serializers.ValidationError('Cette adresse email est déjà utilisée.')  # Erreur d'unicité
        return value  # Renvoie l'email validé


class ChangePasswordSerializer(serializers.Serializer):  # Serializer dédié au changement de mot de passe (pas lié au modèle)
    old_password = serializers.CharField(required=True, write_only=True)  # Ancien mot de passe
    new_password = serializers.CharField(required=True, write_only=True, validators=[validate_password])  # Nouveau mot de passe, validé
    new_password_confirm = serializers.CharField(required=True, write_only=True)  # Confirmation du nouveau mot de passe

    def validate(self, attrs):  # Validation globale portant sur plusieurs champs
        if attrs['new_password'] != attrs['new_password_confirm']:  # Vérifie la concordance des nouveaux mots de passe
            raise serializers.ValidationError({'new_password_confirm': 'Les mots de passe ne correspondent pas.'})  # Erreur si différents
        return attrs  # Renvoie les données validées
