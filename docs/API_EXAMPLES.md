# Exemples de requêtes API

## Health check
```bash
curl http://localhost:8000/api/health/
```

## Créer un compte
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","email":"alice@example.com","password":"Alice12345!","password_confirm":"Alice12345!"}'
```

## Obtenir un token JWT
```bash
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"Admin12345!"}'
```

## Lister les utilisateurs
```bash
curl http://localhost:8000/api/users/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

## Créer un utilisateur en tant qu'admin
```bash
curl -X POST http://localhost:8000/api/users/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"username":"bob","email":"bob@example.com","password":"Bob12345!","password_confirm":"Bob12345!","is_active":true,"is_staff":false}'
```

## Modifier un utilisateur
```bash
curl -X PATCH http://localhost:8000/api/users/2/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"first_name":"Alice","last_name":"Martin"}'
```

## Supprimer un utilisateur
```bash
curl -X DELETE http://localhost:8000/api/users/2/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```
