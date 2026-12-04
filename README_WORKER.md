# Le « Twitch VOD clip checker » (/check) et son Worker

La page `getunclipped.app/check/` est statique (GitHub Pages). Elle appelle un petit service, un **Cloudflare Worker**
(code dans `worker/src/index.js`), qui seul parle à l'API Twitch.

Ce que le Worker renvoie, et rien d'autre : titre de la VOD, nom de la chaîne, durée, nombre de clips, histogramme
(clips par tranche de 5 min). Pas de liste de clips, pas d'URL de clip, pas de timecode précis.

Tout est gratuit (plan Workers Free : 100 000 requêtes par jour).

## État actuel (décembre 2026)

- Worker **déployé depuis le tableau de bord Cloudflare** (pas avec wrangler) :
  `https://unclipped-clip-checker.unclippedsupport.workers.dev`
- Secrets `TWITCH_CLIENT_ID` et `TWITCH_CLIENT_SECRET` ajoutés dans le tableau de bord ; journaux (logs) désactivés.
- `WORKER_URL` rempli dans `tools/check_page.py`.

---

## 1. L'application Twitch (dev.twitch.tv)

1. <https://dev.twitch.tv/console/apps> (authentification à deux facteurs obligatoire), **Register Your Application** :
   - Name : `Unclipped Clip Checker` (unique sur Twitch) ;
   - OAuth Redirect URLs : `http://localhost` (champ obligatoire, jamais utilisé ici) ;
   - Category : `Website Integration` ;
   - Client Type : **Confidential**.
2. **Manage** : note le **Client ID**, puis **New Secret** pour le **Client Secret**. Ne colle le secret **nulle part**
   ailleurs que dans les secrets du Worker (jamais dans le code, le site, un commit ou un message).

> Application Twitch séparée de celle de l'appli Windows : on peut changer son secret sans toucher à l'appli.

## 2. Le Worker dans le tableau de bord Cloudflare

1. <https://dash.cloudflare.com> > **Workers & Pages** > **Create** > Worker, nommé `unclipped-clip-checker`
   (adresse `https://unclipped-clip-checker.<sous-domaine>.workers.dev`).
2. **Edit code** : remplace tout le code par le contenu de `worker/src/index.js`, puis **Deploy**.
3. **Settings** > **Variables and Secrets** : ajoute `TWITCH_CLIENT_ID` et `TWITCH_CLIENT_SECRET`, type **Secret**.
4. **Settings** > **Observability** : journaux désactivés (rien n'est gardé sur les requêtes).

Vérification (remplace l'id par une vraie VOD publique) :

```powershell
curl.exe -s -H "Origin: https://getunclipped.app" https://unclipped-clip-checker.unclippedsupport.workers.dev/vod/1234567890
```

Réponse attendue : `{"title":…,"channel":…,"duration":…,"clips":…,"histogram":[…]}`.
`{"error":"not_configured"}` = un secret manque ; `{"error":"origin_not_allowed"}` sans l'en-tête `Origin` (normal).

## 3. L'adresse du Worker dans le site

`WORKER_URL` dans `tools/check_page.py` (sans barre finale), puis :

```powershell
cd C:\Users\admin2\Documents\unclipped-site
```

```powershell
python tools/build.py
```

```powershell
python tools/check.py
```

Commit et push sur `main` (GitHub Pages publie en ~1 minute).

## Mettre à jour le Worker

Après un changement de `worker/src/index.js` (tests d'abord : `npm test` dans `worker/`), ouvre le Worker dans le tableau
de bord > **Edit code**, colle le nouveau fichier en entier et **Deploy**. Les secrets ne bougent pas.

`worker/wrangler.toml` n'a pas servi au déploiement : il reste comme alternative en ligne de commande
(`npx wrangler login` puis `npx wrangler deploy` dans `worker/`). Attention, un `wrangler deploy` appliquerait aussi
ses réglages (`ALLOWED_ORIGINS`, logs désactivés) au Worker en ligne.

---

## Réglages et limites à connaître

- **Origines autorisées** : sans variable `ALLOWED_ORIGINS` dans le tableau de bord, seul `https://getunclipped.app`
  peut appeler le Worker (valeur par défaut du code). Pour en ajouter une (ex. `https://www.getunclipped.app`) :
  **Settings** > **Variables and Secrets** > variable texte `ALLOWED_ORIGINS`, origines séparées par des virgules,
  en remettant `https://getunclipped.app` dans la liste.
- **Cache 15 min et limite ~20 requêtes/heure/IP** : gardés en mémoire du Worker et dans le cache Cloudflare du
  centre de données. Sur une adresse `*.workers.dev`, la documentation Cloudflare n'est pas claire sur le cache partagé :
  au pire, cache et limite ne valent que par instance du Worker (donc approximatifs). Pour qu'ils soient pleinement
  partagés, il faut brancher le Worker sur un domaine géré par Cloudflare (ex. `api.getunclipped.app`, seulement si le
  DNS du domaine est chez Cloudflare) — facultatif.
- **IP** : jamais stockée en clair. La clé de limite est un HMAC (IP + heure) signé avec le secret Twitch, effacé
  dans l'heure.
- **50 requêtes sortantes par appel** (plan gratuit) : le Worker s'arrête à 48 appels Twitch et à 1 000 clips.
  Les clips sont demandés par fenêtres d'1 h pendant le stream (Helix en perd sur les longues plages), puis jusqu'à 7 jours
  après. Les comptes sont donc des **minimums** (doublons Helix retirés par id).
- **VOD réservée aux abonnés** : détectée seulement si Helix dit `viewable` ≠ `public`. Helix dit parfois `public` pour
  une VOD réservée : dans ce cas les clips (publics) sont quand même comptés.
- **Erreurs renvoyées** : `invalid_vod` (400), `vod_not_found` (404), `subscriber_only` (403), `rate_limited` (429),
  `twitch_quota` (503), `twitch_unavailable` (502), `not_configured` (500 : secrets absents), `origin_not_allowed` (403).
- **Changer le secret Twitch** : « New Secret » sur dev.twitch.tv, puis remplacer `TWITCH_CLIENT_SECRET` dans
  **Settings** > **Variables and Secrets**.
- **Arrêter le service** : supprimer le Worker dans le tableau de bord (**Settings** > **Delete**) et vider `WORKER_URL`.

## Tester en local (sans compte ni clé)

```powershell
cd C:\Users\admin2\Documents\unclipped-site\worker
```

```powershell
npm test
```

Page complète avec un faux Twitch : lance `node dev/mock-server.js` (dossier `worker`) dans un terminal et
`python -m http.server 8000 --bind 127.0.0.1` (racine du site) dans un autre, puis ouvre `http://127.0.0.1:8000/check/`.
Sur localhost, la page appelle le faux Worker (port 8787). VOD de test : `2000000001` (4 h, 122 clips), `2000000002`
(aucun clip), `2000000403` (abonnés), `2000000429` (quota Twitch), autre id = introuvable.
