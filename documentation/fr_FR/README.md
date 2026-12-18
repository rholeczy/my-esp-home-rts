# my-esp-home-rts

<div align="center">
  <img src="../../resources/app-icon.png" alt="Logo maison" width="120">
  <img src="../../resources/websocket.png" alt="Logo WebSocket" width="120">

  <p><strong>Commande à distance de volets roulants Somfy RTS.</strong></p>
  <p>Version 0.4.0 (bêta)</p>
</div>

## Présentation

Ce projet permet de contrôler des volets roulants Somfy RTS avec un ESP32 et un module radio CC1101. L'ESP32 se connecte au serveur WebSocket configuré et reçoit les commandes du backend FastAPI. L'ESP32 n'est pas directement exposé sur Internet.

L'intégration du firmware est basée sur [ESPSomfy-RTS](https://github.com/rstrouse/ESPSomfy-RTS), version `2.4.7`.

## Matériel

Le matériel suivant est nécessaire :

- Une carte de développement ESP32. [Exemple de produit](https://www.amazon.de/dp/B07K68RQTS?ref=ppx_yo2ov_dt_b_fed_asin_title)
- Un module radio CC1101. [Exemple de produit](https://www.amazon.de/dp/B0D6B3885X?ref=ppx_yo2ov_dt_b_fed_asin_title)
- Une antenne compatible avec le module CC1101.
- Une télécommande Somfy RTS pour associer les volets.

Le schéma de montage n'est pas encore disponible. L'ESP32 et le module CC1101 doivent rester alimentés après la configuration.

## Prérequis

- [Arduino IDE](https://docs.arduino.cc/software/ide/)
- Python 3.9 ou une version ultérieure
- Un ESP32 connecté en USB

Installez les paquets suivants depuis Arduino IDE :

| Emplacement | Paquet | Version |
| --- | --- | --- |
| Gestionnaire de cartes | `esp32` par Espressif Systems | `2.0.10` |
| Gestionnaire de bibliothèques | `ArduinoJson` par Benoit Blanchon | `6.21.3` |
| Gestionnaire de bibliothèques | `PubSubClient` par Nick O'Leary | `2.8` |
| Gestionnaire de bibliothèques | `SmartRC-CC1101-Driver-Lib` par SmartRC | `2.5.7` |
| Gestionnaire de bibliothèques | `WebSockets` par Markus Sattler | `2.4.0` |

## Configuration WebSocket de l'ESP32

La configuration WebSocket est personnelle et n'est pas enregistrée dans le dépôt.

1. Ouvrez le dossier `SomfyController` dans Arduino IDE.
2. Copiez `RemoteWebSocketConfig.example.h` et renommez la copie en `RemoteWebSocketConfig.h`.
3. Renseignez l'hôte WebSocket, le chemin, l'identifiant de l'appareil et le certificat d'autorité dans `RemoteWebSocketConfig.h`.
4. Compilez et téléversez le sketch sur l'ESP32.

Le même exemple de configuration est aussi disponible dans `firmware/espsomfy-rts-2.4.7`.

## Restaurer le système de fichiers web de l'ESP32

`firmware/SomfyController.littlefs.bin` contient le système de fichiers web par défaut d'ESPSomfy-RTS. Il fournit l'interface web locale de l'ESP32 utilisée pour la première configuration du Wi-Fi, de la radio et des volets.

Téléversez ce fichier uniquement si l'interface locale affiche une erreur comme `Error opening /index.html`, ou après avoir effacé la mémoire flash de l'ESP32. Cette opération remplace le système de fichiers de l'ESP32 et supprime sa configuration enregistrée, y compris les réglages Wi-Fi et les volets.

Avec l'ESP32 connecté en USB, lancez la commande suivante depuis la racine du projet. Remplacez `<serial-port>` par le port série affiché par Arduino IDE, par exemple `/dev/cu.usbserial-0001` sur macOS.

```bash
/Users/<your-user>/Library/Arduino15/packages/esp32/tools/esptool_py/4.5.1/esptool --chip esp32 --port <serial-port> --baud 115200 write_flash 0x290000 firmware/SomfyController.littlefs.bin
```

Redémarrez l'ESP32 à la fin de la commande, puis refaites sa configuration depuis son interface web locale.

## Configurer ESPSomfy-RTS

Après le téléversement du sketch, effectuez la première configuration depuis l'interface web de l'ESP32.

1. Connectez-vous au réseau Wi-Fi temporaire créé par l'ESP32.
2. Configurez le réseau Wi-Fi de la maison depuis l'interface ESPSomfy-RTS.
3. Redémarrez l'ESP32.
4. Trouvez son adresse IP privée dans l'interface d'administration du routeur.
5. Ouvrez l'interface de l'ESP32 dans un navigateur avec cette adresse IP.
6. Configurez et activez le module radio.
7. Ajoutez un volet avec **Add Shade** et choisissez son nom.
8. Mettez le volet en mode association en maintenant le bouton `PROG` de sa télécommande physique jusqu'à ce que le volet bouge.
9. Appuyez une fois sur `PROG` dans l'interface ESPSomfy-RTS. Le volet doit bouger une deuxième fois pour confirmer l'association.
10. Réglez **Repeat Commands** sur deux ou trois répétitions, enregistrez le volet, puis testez les boutons Up, My et Down.

Si le volet ne répond pas, modifiez sa configuration et recommencez l'association. La [documentation officielle d'ESPSomfy-RTS](https://github.com/rstrouse/ESPSomfy-RTS/wiki) contient davantage de détails sur la configuration.

Les identifiants des volets sont attribués dans l'ordre de leur ajout. Par exemple, les trois premiers volets ont les identifiants `1`, `2` et `3`.

## Authentification

Toutes les routes de l'API demandent une connexion, sauf la documentation de l'API et le WebSocket de l'ESP32 (`/ws/device`). Le frontend affiche une page de connexion et vous garde connecté grâce à un jeton valable 30 jours.

Renseignez ces valeurs dans `.env` (voir `.env.example`) :

- `SECRET_KEY` : signe les jetons, au moins 32 caractères. La modifier déconnecte tout le monde.
- `ADMIN_USERNAME` et `ADMIN_PASSWORD` : le compte administrateur (mot de passe d'au moins 12 caractères), créé au démarrage uniquement si aucun utilisateur n'existe encore. Les modifier plus tard ne change pas les comptes existants.

Vous pouvez vous connecter avec votre nom d'utilisateur ou votre adresse email (une fois celle-ci renseignée dans votre profil). La même limite de 5 tentatives s'applique aux deux.

Depuis le menu de l'avatar dans l'en-tête, vous pouvez modifier votre profil : nom d'utilisateur, email, mot de passe et photo de profil (affichée en rond, avec la première lettre de votre nom d'utilisateur par défaut). Les photos sont redimensionnées en 256×256 et stockées en base.

Après 5 tentatives échouées (un mauvais mot de passe actuel lors d'un changement compte aussi), le compte est verrouillé, même avec le bon mot de passe, et ses jetons cessent de fonctionner. Pour le réactiver, exécutez dans PostgreSQL :

```sql
UPDATE users SET is_locked = false, failed_attempts = 0, locked_at = NULL WHERE username = 'admin';
```

## Programmation et commandes groupées

La page d'accueil propose les boutons **Open all** et **Close all** qui envoient la commande à tous les volets, l'un après l'autre.

La page **Schedules** fonctionne comme les alarmes de l'Horloge Apple : chaque programme a une heure, les jours de répétition (aucun jour = une seule fois, puis il se désactive), une action (ouvrir ou fermer), les volets concernés (tous, y compris ceux ajoutés plus tard, ou une sélection), une étiquette facultative et un interrupteur.

C'est le backend qui exécute les programmes : ils fonctionnent même sans navigateur ouvert. Réglez le fuseau horaire dans `.env` (`TIMEZONE`, par défaut `Europe/Paris`). Un programme dont l'heure passe alors que l'ESP32 est hors ligne est ignoré, pas reporté.

## Administration et logs

Les comptes administrateurs ont une icône d'engrenage dans l'en-tête, qui ouvre la page **Administration**. Elle contient un onglet **Logs** et un onglet **Users** (la gestion des utilisateurs n'est pas encore disponible).

Les logs enregistrent les connexions (échecs et verrouillages compris), les modifications de profil, les commandes de volets, les changements de volets et de programmes, les exécutions de programmes et les connexions de l'ESP32. Consultez-les par jour (selon `TIMEZONE`) et filtrez par niveau. Les logs de plus de 7 jours sont supprimés automatiquement, et les mots de passe ne sont jamais enregistrés.

Le statut administrateur est donné au compte créé depuis `ADMIN_USERNAME`. Lors d'une mise à jour, le premier compte existant devient administrateur. Pour promouvoir un autre compte, exécutez dans PostgreSQL :

```sql
UPDATE users SET is_admin = true WHERE username = 'someone';
```

## Lancer le backend en local

Depuis la racine du projet :

```bash
cp .env.example .env   # puis modifiez les valeurs, voir ci-dessous
cd backend
python3 -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Le backend lit les variables `POSTGRES_*` depuis le fichier `.env` à la racine du projet (`POSTGRES_HOST` doit pointer vers un PostgreSQL accessible, `localhost` par défaut). Vous pouvez aussi définir une `DATABASE_URL` complète, qui est prioritaire.

Le schéma de la base est géré par des migrations [Alembic](https://alembic.sqlalchemy.org) dans `backend/app/migrations/versions/`, appliquées automatiquement au démarrage (comme le ferait Flyway). Pour modifier le schéma, changez les modèles, puis générez une migration depuis `backend/` et relisez-la :

```bash
alembic revision --autogenerate -m "décrivez le changement"
```

Les bases créées avant Alembic sont mises à niveau sur place, sans perte de données.

L'API locale est disponible à l'adresse `http://127.0.0.1:8000`. La documentation de l'API est disponible à l'adresse `http://127.0.0.1:8000/docs`.

Pour envoyer une commande au volet `1`, récupérez d'abord un jeton, puis utilisez-le :

```bash
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"VOTRE_MOT_DE_PASSE"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['access_token'])")
curl -X POST http://127.0.0.1:8000/shutters/1/down -H "Authorization: Bearer $TOKEN"
```

Les commandes disponibles sont `up`, `my` et `down`.

## Lancer le frontend et le backend avec Docker

Les identifiants de la base de données sont lus depuis un fichier `.env` à la racine du projet, ignoré par git. Créez-le à partir du modèle et choisissez vos propres valeurs :

```bash
cp .env.example .env
```

Puis, depuis la racine du projet, construisez et démarrez les deux services :

```bash
docker compose up --build
```

Le frontend Vue est disponible à l'adresse [http://localhost:8080](http://localhost:8080). Le backend FastAPI est disponible à l'adresse [http://localhost:8000](http://localhost:8000), avec sa documentation d'API à l'adresse [http://localhost:8000/docs](http://localhost:8000/docs). PostgreSQL 15 s'exécute dans son propre conteneur et conserve ses données dans le volume Docker `postgres_data`.

Le conteneur du frontend redirige aussi les requêtes commençant par `/api/` vers le backend. Les futurs appels d'API du frontend peuvent donc utiliser des URL relatives, par exemple `/api/health`, sans configuration CORS.

Pour arrêter les services, appuyez sur `Ctrl+C`. Pour les exécuter en arrière-plan, utilisez :

```bash
docker compose up --build -d
```

Puis arrêtez-les avec :

```bash
docker compose down
```

## Simuler une connexion ESP32

Installez [websocat](https://github.com/vi/websocat), démarrez le backend, puis ouvrez un deuxième terminal :

```bash
websocat ws://127.0.0.1:8000/ws/device
```

Après l'ouverture de la connexion, envoyez le message suivant :

```json
{"type":"device_hello","device_id":"esp32-somfy"}
```

Dans un autre terminal, envoyez une commande avec `curl`. Le JSON de la commande est affiché dans le terminal `websocat`.
