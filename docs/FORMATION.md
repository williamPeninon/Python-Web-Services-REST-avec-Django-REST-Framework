# Déroulé pédagogique proposé

## Jour 1 — Principes REST et développement d'API

### 1. Introduction REST
- Ressource : `/api/users/`
- Verbes HTTP : `GET`, `POST`, `PUT`, `PATCH`, `DELETE`
- Codes HTTP : `200`, `201`, `204`, `400`, `401`, `403`, `404`
- Travaux pratiques : tester `/api/health/`, lire la documentation Swagger.

### 2. Manipulation JSON
- Payload de création utilisateur.
- Réponse JSON d'une ressource utilisateur.
- Gestion des erreurs de validation.

### 3. Création API avec DRF
- Serializer.
- ViewSet.
- Router.
- Permissions.
- Travaux pratiques : ajouter un champ, filtrer, rechercher, trier.

## Jour 2 — Sécurisation et déploiement

### 1. JWT et permissions
- Endpoint `/api/auth/token/`.
- Header `Authorization: Bearer <token>`.
- Admin : CRUD complet.
- Utilisateur standard : accès limité à son profil.

### 2. API avancée
- Middleware `RequestLogMiddleware`.
- Gestion d'erreurs centralisée.
- Documentation OpenAPI.
- Debug Toolbar.

### 3. Déploiement Linux
- Gunicorn.
- Nginx reverse proxy.
- Variables d'environnement.
- Collecte des fichiers statiques.
- Service systemd.
