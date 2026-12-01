
# TransConnect
## Workshop PFW 2026-2027 — Sécurisation de l'API REST

Projet Django REST Framework — Jalon 2

---

# 1. Présentation

TransConnect est une application de gestion du transport et des expéditions.

L'API REST permet de gérer quatre ressources principales :

- Entreprise
- Expedition
- Vehicule
- Offre

L'objectif de ce workshop est de sécuriser l'API REST en utilisant l'authentification, les permissions personnalisées et JWT.

# 2. Workshop Sécurité — Partie A

## 2.1 Les trois failles observées

Avant la sécurisation, l'API présentait plusieurs vulnérabilités :

### Faille 1 : absence d'authentification

Un utilisateur non connecté pouvait accéder aux ressources de l'API.

Il pouvait consulter les expéditions sans fournir d'identifiants.

### Faille 2 : absence de contrôle des permissions

Un transporteur pouvait essayer de créer ou de supprimer une expédition alors que cette opération est réservée au chargeur propriétaire ou à l'administrateur.

### Faille 3 : confiance dans les données envoyées par le client

Lors de la création d'une expédition, le client pouvait envoyer lui-même l'identifiant de l'entreprise dans le champ entreprise.

Cela permettait potentiellement de créer une expédition au nom d'une autre entreprise.

## 2.2 Solutions apportées

Les mécanismes suivants ont été implémentés :

- Basic Authentication
- Session Authentication
- Token Authentication
- JWT Authentication
- IsAuthenticated
- Permissions personnalisées par rôle
- Vérification de la propriété des ressources

## 2.3 Matrice des tests HTTP 401 / 403

| N° | Compte | Requête | Résultat attendu |
|---|---|---|---|
| 1 | Anonyme | GET /api/expeditions/ | 401 |
| 2 | Token invalide | GET /api/expeditions/ | 401 |
| 3 | chargeur_a | GET /api/expeditions/ | 200 |
| 4 | transporteur_a | POST /api/expeditions/ | 403 |
| 5 | chargeur_a | POST valide | 201 |
| 6 | chargeur_a | PATCH expédition de chargeur_b | 403 |
| 7 | chargeur_a | PATCH sa propre expédition | 200 |
| 8 | chargeur_a | DELETE sa propre expédition | 204 |
| 9 | admin_a | DELETE expédition de chargeur_b | 204 |
| 10 | transporteur_a | DELETE expédition | 403 |

### Résultats observés

À compléter après l'exécution des tests.

| N° | Résultat observé | Validation |
|---|---|---|
| 1 | À compléter | À vérifier |
| 2 | À compléter | À vérifier |
| 3 | À compléter | À vérifier |
| 4 | À compléter | À vérifier |
| 5 | À compléter | À vérifier |
| 6 | À compléter | À vérifier |
| 7 | À compléter | À vérifier |
| 8 | À compléter | À vérifier |
| 9 | À compléter | À vérifier |
| 10 | À compléter | À vérifier |

## 2.4 Questions de la partie A

### Question 1 : Pourquoi le cas 1 renvoie-t-il 401 alors que le cas 4 renvoie 403 ?

401 Unauthorized signifie que l'utilisateur n'est pas authentifié ou que son token est invalide.

403 Forbidden signifie que l'utilisateur est authentifié, mais qu'il ne possède pas les permissions nécessaires pour effectuer l'action demandée.

### Question 2 : Que se passe-t-il si SessionAuthentication est placée en premier ?

Avec SessionAuthentication en premier, un utilisateur anonyme peut recevoir une réponse 403 au lieu de 401.

C'est pourquoi TokenAuthentication est placé avant SessionAuthentication dans la configuration.

### Question 3 : Un chargeur peut-il modifier le statut de sa propre expédition ?

Un chargeur ne devrait pas pouvoir modifier librement le statut de son expédition.

Il faudrait prévoir des permissions spécifiques par action et contrôler les transitions autorisées entre les statuts.

Par exemple, seul le système ou un utilisateur autorisé devrait pouvoir déclarer une expédition livrée.

---

# 3. Sécurité — Partie B

## 3.1 Authentification JWT

La bibliothèque SimpleJWT a été installée pour ajouter l'authentification JWT.

Configuration :

- Access token : 15 minutes.
- Refresh token : 1 jour.
- USER_ID_FIELD : user_id.

Routes :

| Route | Fonction |
|---|---|
| /api/auth/jwt/ | Obtenir access et refresh |
| /api/auth/jwt/refresh/ | Renouveler access |
| /api/auth/token/ | Obtenir un token DRF |

### Pourquoi ne faut-il jamais mettre d'information secrète dans un JWT ?

Un JWT est signé, mais son contenu n'est pas chiffré par défaut.

Son payload peut être décodé par toute personne qui possède le token.

Il ne faut donc jamais y stocker des mots de passe, des clés secrètes ou des informations confidentielles.

## 3.2 Comparaison Token DRF / JWT

| Critère | Token DRF | JWT SimpleJWT |
|---|---|---|
| Où est-il vérifié ? | En base de données | Signature et contenu du token |
| Durée de vie | Sans expiration automatique par défaut | Access 15 min, Refresh 1 jour |
| Comment le révoquer ? | Supprimer le token en base | Le renouvellement peut être contrôlé par une blacklist si elle est configurée |
| Idéal pour | Applications simples | Applications mobiles et ERP |

---

# 4. Matrice finale des permissions

| Ressource | Lecture | Création | Modification / suppression |
|---|---|---|---|
| Expedition | Tout utilisateur authentifié | Chargeur de sa propre entreprise | Chargeur propriétaire ou admin |
| Offre | Transporteur : ses offres ; Chargeur : offres de ses expéditions ; Admin : toutes | Transporteur de sa propre entreprise | Transporteur propriétaire ou admin |
| Vehicule | Tout utilisateur authentifié | Transporteur de sa propre entreprise | Transporteur propriétaire ou admin |
| Entreprise | Tout utilisateur authentifié | Non exposée par l'API | Non exposée par l'API |

## 4.1 Permissions personnalisées

Les permissions suivantes ont été implémentées dans config/permissions.py :

- IsChargeur
- IsTransporteur
- IsOwnerEntrepriseOrAdmin

## 4.2 Protection des entreprises

L'entreprise d'un utilisateur est automatiquement déterminée à partir de son compte authentifié.

Le client ne peut pas choisir une autre entreprise lors de la création d'une expédition ou d'un véhicule.

Pour une offre, le transporteur est automatiquement déduit de l'utilisateur connecté.

## 4.3 Protection des offres

Les offres sont filtrées selon le rôle :

- Administrateur : toutes les offres.
- Transporteur : ses propres offres.
- Chargeur : les offres reçues sur ses expéditions.

L'accès à /api/expeditions/{id}/offres/ est réservé au chargeur propriétaire ou à l'administrateur.

---

# 5. Tests automatisés

Les tests de sécurité sont regroupés dans :

ExpeditionsApp/tests.py

Ils vérifient notamment :

- L'accès anonyme.
- Les permissions par rôle.
- La propriété des expéditions.
- La propriété des véhicules.
- Le filtrage des offres.
- L'accès aux offres des expéditions.
- Le caractère lecture seule de l'API Entreprise.

Commande d'exécution :

```bash
python manage.py test ExpeditionsApp
```

### Résultats des tests

À compléter après exécution :

- Nombre de tests exécutés : à compléter.
- Nombre de tests réussis : à compléter.
- Nombre de tests échoués : à compléter.

---

# 6. Sécurité des informations sensibles

Les informations suivantes ne doivent jamais être publiées sur GitHub :

- Mots de passe.
- Tokens d'authentification.
- SECRET_KEY.
- Fichiers .env.

Les fichiers sensibles sont exclus du dépôt à l'aide de .gitignore.

Aucun mot de passe ni token de test ne doit être ajouté à ce README.

---

# 7. Conclusion

Ce workshop a permis de renforcer la sécurité de l'API REST TransConnect.

L'authentification permet d'identifier les utilisateurs, tandis que les permissions personnalisées limitent les actions selon leur rôle et leur entreprise.

L'intégration de JWT permet également de gérer des sessions d'authentification adaptées aux applications mobiles et aux ERP.

Les tests automatisés permettent de vérifier que les ressources sont protégées et que seuls les utilisateurs autorisés peuvent effectuer les opérations demandées.

---

Projet : TransConnect
Module : Python Framework for the Web
Année universitaire : 2026-2027
