# Mettre en ligne le « Twitch VOD clip checker » (/check)

La page `getunclipped.app/check/` est statique (GitHub Pages). Elle appelle un petit service, un **Cloudflare Worker**
(dossier `worker/`), qui seul parle à l'API Twitch. Tant que l'adresse du Worker n'est pas collée dans la config du site,
la page affiche « The clip checker isn't available right now ».

Ce que le Worker renvoie, et rien d'autre : titre de la VOD, nom de la chaîne, durée, nombre de clips, histogramme
(clips par tranche de 5 min). Pas de liste de clips, pas d'URL de clip, pas de timecode précis.

Tout est gratuit (plan Workers Free : 100 000 requêtes par jour). Compte environ 20 minutes.

---

## 1. Créer l'application Twitch (dev.twitch.tv)

1. Va sur <https://dev.twitch.tv/console/apps> et connecte-toi avec ton compte Twitch
   (Twitch exige l'authentification à deux facteurs pour la console développeur).
2. **Register Your Application** :
   - Name : `Unclipped Clip Checker` (le nom doit être unique sur Twitch ; ajoute un mot si refusé) ;
   - OAuth Redirect URLs : `http://localhost` (champ obligatoire, jamais utilisé ici) ;
   - Category : `Website Integration` ;
   - Client Type : **Confidential**.
3. Clique sur **Create**, puis **Manage** sur l'application.
4. Note le **Client ID** (public), puis clique sur **New Secret** et copie le **Client Secret**.
   Ne le colle **nulle part** dans le code, le site, un commit ou un message : seulement dans la commande de l'étape 3.

> Ce n'est pas le Client ID de l'appli Windows : utilise une application Twitch à part, pour pouvoir changer
> son secret sans toucher à l'appli.

## 2. Créer le compte Cloudflare

1. Inscription gratuite sur <https://dash.cloudflare.com/sign-up>, puis valide l'e-mail.
2. Dans le tableau de bord : **Workers & Pages**. Cloudflare te fait choisir un sous-domaine
   `<quelque-chose>.workers.dev` : c'est là que vivra le Worker.

## 3. Ajouter les deux secrets

Dans un terminal PowerShell, depuis le dossier du Worker (Node.js est déjà installé sur ce PC) :

```powershell
cd C:\Users\admin2\Documents\unclipped-site\worker
```

```powershell
npx wrangler login
```

Le navigateur s'ouvre : autorise Wrangler sur ton compte Cloudflare.

```powershell
npx wrangler secret put TWITCH_CLIENT_ID
```

```powershell
npx wrangler secret put TWITCH_CLIENT_SECRET
```

Chaque commande demande la valeur : colle-la et valide (elle ne s'affiche pas). Si Wrangler demande de créer le Worker
`unclipped-clip-checker`, réponds oui. Les secrets restent chez Cloudflare, chiffrés ; ils ne sont jamais dans le dépôt.

## 4. Déployer

```powershell
npx wrangler deploy
```

À la fin, Wrangler affiche l'adresse, par exemple `https://unclipped-clip-checker.<sous-domaine>.workers.dev`.

Vérification (remplace l'adresse et l'id par une vraie VOD publique) :

```powershell
curl.exe -s -H "Origin: https://getunclipped.app" https://unclipped-clip-checker.<sous-domaine>.workers.dev/vod/1234567890
```

Réponse attendue : `{"title":…,"channel":…,"duration":…,"clips":…,"histogram":[…]}`. Sans l'en-tête `Origin` du site,
la réponse est `{"error":"origin_not_allowed"}` (normal : seul getunclipped.app peut l'appeler).

## 5. Coller l'URL du Worker dans la config du site

1. Ouvre `tools/check_page.py` et remplis la constante, **sans barre finale** :
   ```python
   WORKER_URL = "https://unclipped-clip-checker.<sous-domaine>.workers.dev"
   ```
2. Régénère et vérifie le site :
   ```powershell
   cd C:\Users\admin2\Documents\unclipped-site
   ```
   ```powershell
   python tools/build.py
   ```
   ```powershell
   python tools/check.py
   ```
3. Commit et push sur `main` (GitHub Pages publie en ~1 minute), puis teste `https://getunclipped.app/check/`.

---

## Réglages et limites à connaître

- **Origines autorisées** : `ALLOWED_ORIGINS` dans `worker/wrangler.toml` (getunclipped.app et www). Après un changement :
  `npx wrangler deploy`.
- **Cache 15 min et limite ~20 requêtes/heure/IP** : gardés en mémoire du Worker et dans le cache Cloudflare du
  centre de données. Sur une adresse `*.workers.dev`, la documentation Cloudflare n'est pas claire sur le cache partagé :
  au pire, cache et limite ne valent que par instance du Worker (donc approximatifs). Pour qu'ils soient pleinement
  partagés, il faut brancher le Worker sur un domaine géré par Cloudflare (ex. `api.getunclipped.app`, seulement si le
  DNS du domaine est chez Cloudflare) — facultatif.
- **IP** : jamais stockée en clair. La clé de limite est un HMAC (IP + heure) signé avec le secret Twitch, effacé
  dans l'heure. Les journaux Cloudflare du Worker sont désactivés (`[observability] enabled = false`).
- **50 requêtes sortantes par appel** (plan gratuit) : le Worker s'arrête à 48 appels Twitch et à 1 000 clips.
  Les clips sont demandés par fenêtres d'1 h pendant le stream (Helix en perd sur les longues plages), puis jusqu'à 7 jours
  après. Les comptes sont donc des **minimums** (doublons Helix retirés par id).
- **VOD réservée aux abonnés** : détectée seulement si Helix dit `viewable` ≠ `public`. Helix dit parfois `public` pour
  une VOD réservée : dans ce cas les clips (publics) sont quand même comptés.
- **Erreurs renvoyées** : `invalid_vod` (400), `vod_not_found` (404), `subscriber_only` (403), `rate_limited` (429),
  `twitch_quota` (503), `twitch_unavailable` (502), `not_configured` (500 : secrets absents), `origin_not_allowed` (403).
- **Changer le secret Twitch** : « New Secret » sur dev.twitch.tv, puis `npx wrangler secret put TWITCH_CLIENT_SECRET`.
- **Arrêter le service** : `npx wrangler delete` (et vider `WORKER_URL`).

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
