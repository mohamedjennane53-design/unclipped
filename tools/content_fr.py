"""Pages en français : accueil (/fr/), guide du clipping, gagner de l'argent avec le clipping.
Adaptées de l'anglais, pas traduites mot à mot. Mêmes faits que la version anglaise."""

CR = '<a href="https://contentrewards.com/articles/clipping-data" hreflang="en">les données de clipping de Content Rewards</a>'

FR_GUIDE = dict(
    path="/fr/guide-clipping/", lang="fr", short="Guide du clipping", toc=True, image="results",
    title="Le guide complet du clipping de streams en 2026 | Unclipped",
    desc="Clipper des streams en 2026 : choisir un streamer, trouver les moments, éviter les doublons, monter en 9:16, publier et être payé.",
    h1="Le guide complet du clipping de streams en 2026",
    intro=("Clipper un stream, c’est quelques étapes : choisir un streamer qu’on a le droit de clipper, trouver les moments "
           "qui valent le coup, vérifier qu’ils ne sont pas déjà clippés partout, les monter pour les formats verticaux, "
           "les publier, et être payé si on travaille sur une campagne. Ce guide reprend chaque étape. Il explique aussi "
           "où intervient Unclipped, une appli Windows qui repère les pics de voix et de chat dans une VOD et affiche "
           "combien de clips Twitch couvrent déjà chaque moment."),
    alternates={"en": "/guide/", "fr": "/fr/guide-clipping/"},
    sections=[
        ("Choisir un streamer", [
            "Commencez par l’autorisation. Clippez vos propres streams, ceux de créateurs qui autorisent le clipping, ou ceux d’une campagne de clipping. Une campagne indique qui vous pouvez clipper, où publier et les règles de chaque vidéo. Si un streamer ne l’autorise pas, ne republiez pas son contenu.",
            "Choisissez des streamers dont vous comprenez le contenu : leurs blagues récurrentes, leurs amis, leurs jeux. Vous verrez mieux pourquoi un moment compte, et vous trouverez plus facilement un titre.",
            "Les streams longs donnent plus de matière, mais prennent plus de temps à parcourir. C’est là qu’un outil aide : il lit toute la VOD, y compris les heures qu’on saute d’habitude.",
        ]),
        ("Trouver les moments", [
            "Un bon clip part presque toujours d’une réaction : le streamer crie, rit ou se tait d’un coup, et le chat s’emballe. Ces réactions laissent des traces mesurables : la voix monte, le chat écrit en majuscules, recopie le même message, et beaucoup de gens différents écrivent en même temps.",
            "À la main, on fait défiler la VOD, on lit le replay du chat et on note les timecodes. Ça marche, mais sur un stream de plusieurs heures c’est long, et les dernières heures passent souvent à la trappe.",
            "Avec Unclipped, vous collez le lien de la VOD (Twitch, Kick ou YouTube) et l’appli mesure ces signaux sur tout le stream. Chaque signal est comparé au niveau normal de ce stream : un stream calme et un stream bruyant sont jugés chacun sur leurs propres bases. Vous obtenez une liste de moments, chacun avec la raison pour laquelle il est remonté.",
            ("img", "moments", "La liste des moments dans Unclipped, avec la raison, les signaux et le nombre de clips Twitch de chacun."),
            'La méthode détaillée (en anglais) : <a href="/twitch-vod-highlight-finder/" hreflang="en">trouver les meilleurs moments d’une VOD Twitch</a>.',
        ]),
        ("Éviter les doublons", [
            "Les plus gros moments d’un stream sont clippés par beaucoup de monde. Quand des dizaines de clippeurs publient le même moment, les copies se disputent les mêmes spectateurs, et les plateformes enterrent la plupart d’entre elles. Un moment un peu moins fort, sans clip Twitch, peut valoir plus que la dixième copie du plus gros.",
            "Avant de couper, regardez ce qui existe déjà. Unclipped lit les clips créés sur Twitch pour la VOD et affiche, pour chaque moment, « No Twitch clips yet » ou « N Twitch clips ». Les comptes sont des minimums, car les plateformes ne renvoient pas toujours tous les clips, et seuls les clips Twitch et Kick sont comptés : les reposts sur TikTok, Shorts ou Reels ne sont pas vus.",
            'Plus de détails (en anglais) : <a href="/duplicate-clips/" hreflang="en">pourquoi les clips en double font peu de vues</a>.',
        ]),
        ("Monter en 9:16", [
            "Les plateformes courtes sont verticales, les streams horizontaux. Il faut choisir ce qui reste dans le cadre : un recadrage centré, la facecam au-dessus du jeu, ou un zoom sur l’action.",
            "Unclipped peut exporter chaque moment en MP4 déjà recadré en vertical 9:16, centré. Pour une mise en page avec facecam, exportez le MP4 horizontal ou une timeline et montez-la dans votre logiciel.",
            ("ul", ["Gardez l’action dans le cadre vertical du début à la fin.",
                    "Soignez la première seconde : c’est elle qui retient le spectateur.",
                    "Coupez les temps morts avant et après la réaction."]),
        ]),
        ("Ajouter des sous-titres", [
            "Beaucoup de gens regardent sans le son, et les streamers parlent vite. La plupart des logiciels génèrent des sous-titres automatiquement : relisez-les, car les noms et l’argot sont souvent mal transcrits. Gardez-les gros, et loin du bas et du côté droit de l’écran, où les plateformes affichent leurs boutons.",
            "Unclipped peut les ajouter lui-même : la parole est reconnue sur votre PC, avec 7 styles incrustés dans le MP4, et les exports en timeline ont un fichier .srt modifiable.",
        ]),
        ("Choisir la bonne durée", [
            "Il n’y a pas de durée idéale unique : un clip doit durer ce que dure le moment, avec la mise en place, la réaction et une courte fin. Deux limites pratiques comptent. Les campagnes fixent souvent une durée minimale ou maximale : lisez le brief. Et TikTok ne rémunère, via son programme de récompenses, que les vidéos de plus d’une minute. Le mode TikTok d’Unclipped rend chaque moment long de 61 secondes ou plus, avec un début plus proche du pic.",
        ]),
        ("Publier sur TikTok, Shorts et Reels", [
            ("ul", ["Un titre qui dit ce qui se passe sans tout révéler.",
                    "Créditez le streamer et suivez les règles de la campagne (tags, liens, mentions).",
                    "Vérifiez les règles actuelles de chaque plateforme sur la durée et le contenu republié."]),
            "Notez ce que vous publiez et quand, surtout sur les campagnes où vous soumettez vos liens pour être payé.",
        ]),
        ("Être payé", [
            f"La plupart des clippeurs sont payés via des campagnes : une marque ou un créateur paie les vues des clips publiés. Content Rewards se présente comme une place de marché indépendante de Whop, Whop traitant les paiements. À titre d’estimation, {CR} indiquaient un taux médian affiché de 1,0875 $ pour 1 000 vues sur 707 campagnes (10 novembre 2026), puis 1,00 $ lors d’une mise à jour (23 novembre 2026). Ce sont des taux affichés, pas des gains réels.",
            'Tout est détaillé dans <a href="/fr/gagner-argent-clipping/">gagner de l’argent avec le clipping</a>.',
        ]),
        ("Les erreurs fréquentes", [
            ("ul", ["Clipper sans autorisation.",
                    "Publier le moment que tout le monde a déjà publié.",
                    "Ne regarder que les premières heures d’un stream.",
                    "Des intros trop longues avant l’action.",
                    "Des sous-titres illisibles ou cachés par les boutons de la plateforme.",
                    "Ignorer le brief de la campagne.",
                    "Compter sur un nombre de vues garanti : aucun outil ne peut le promettre."]),
        ]),
        ("Les outils", [
            'On peut clipper avec un lecteur vidéo et un logiciel de montage. Les outils font gagner du temps sur les longues VODs. Unclipped trouve les moments, montre ce qui est déjà clippé sur Twitch et exporte vers votre logiciel. Comparatif honnête (en anglais) : <a href="/best-clipping-tools/" hreflang="en">les meilleurs outils de clipping</a>. Pour revenir à l’appli : <a href="/fr/">la page d’accueil d’Unclipped en français</a>.',
        ]),
    ],
    faq=[
        ("Faut-il un outil pour clipper des streams ?", "Non, on peut tout faire à la main. Un outil fait gagner du temps sur les longues VODs et montre ce qui est déjà clippé."),
        ("Quels formats exporter ?", "Une timeline pour votre logiciel de montage, ou des fichiers MP4. Utilisez le vertical 9:16 pour TikTok, Reels et Shorts."),
        ("Unclipped est-il gratuit ?", "Il existe une version gratuite : 1 analyse par semaine, 10 moments sur 20, 3 clips MP4 en 720p. Pro coûte 39 € une seule fois."),
        ("Unclipped ajoute-t-il des sous-titres ?", "Oui. Les sous-titres automatiques sont faits sur votre PC et incrustés dans le MP4, en 7 styles."),
    ],
    neighbours=["/fr/gagner-argent-clipping/", "/fr/"],
)

FR_MONEY = dict(
    path="/fr/gagner-argent-clipping/", lang="fr", short="Gagner de l’argent avec le clipping", image="export",
    title="Gagner de l’argent avec le clipping (Whop, Content Rewards)",
    desc="Comment les clippeurs sont payés en 2026 : campagnes Content Rewards et Whop, taux pour 1 000 vues avec sources, streams Kick et pièges à éviter.",
    h1="Gagner de l’argent avec le clipping (Whop, Content Rewards, Kick)",
    intro=("La plupart des clippeurs sont payés via des campagnes : une marque ou un créateur paie les vues des clips que vous "
           "publiez. Des places de marché comme Content Rewards listent ces campagnes, et Whop traite les paiements. Les taux "
           "varient selon la campagne ; à titre d’estimation, Content Rewards indiquait un taux médian affiché d’environ 1 $ "
           "pour 1 000 vues en novembre 2026. Rien ne garantit des revenus. Unclipped ne vous paie pas : il vous aide à "
           "trouver les moments plus vite."),
    alternates={"en": "/make-money-clipping/", "fr": "/fr/gagner-argent-clipping/"},
    sections=[
        ("Les façons d’être payé", [
            ("ul", ["<strong>Aux vues (CPM)</strong> : un montant pour 1 000 vues sur vos clips.",
                    "<strong>Au post</strong> : un montant fixe par vidéo acceptée.",
                    "<strong>Forfait</strong> : un paiement régulier pour clipper un créateur sur une période.",
                    "<strong>Cagnotte</strong> : un budget partagé entre clippeurs selon les résultats.",
                    "<strong>En direct</strong> : un streamer vous paie pour clipper sa chaîne."]),
            "Content Rewards cite lui-même ces modèles (CPM, au post, forfait, cagnotte) sur son site.",
        ]),
        ("Content Rewards et Whop", [
            "Content Rewards se présente comme une place de marché de campagnes de clipping et d’UGC : des marques et des agences lancent des campagnes, et les créateurs sont payés pour les vues de leurs vidéos. Le site précise être géré par Content Rewards Inc., indépendant de Whop, et que Whop traite les paiements. « Whop Content Rewards » est, d’après eux, un ancien nom.",
            "Toujours d’après leurs pages, Content Rewards prélève 10 % sur la rémunération aux vues des créateurs. Vérifiez les conditions à jour sur leur site.",
        ]),
        ("Combien paient les campagnes", [
            f"Le 10 novembre 2026, {CR} indiquaient un taux médian affiché de 1,0875 $ pour 1 000 vues sur 707 campagnes actives. Une vérification le 16 novembre donnait une médiane de 1,00 $ sur 710 campagnes à taux fixe, et la mise à jour du 23 novembre aussi 1,00 $.",
            "Ce sont des estimations : des taux affichés par les campagnes, pas ce que les clippeurs ont réellement gagné, comme la page le précise elle-même. Vos revenus dépendent de la campagne, des vues et des frais.",
        ]),
        ("Et Kick ?", [
            "Les streams Kick se clippent comme les autres quand le créateur l’autorise, et certaines campagnes peuvent inclure des créateurs Kick. Nous n’avons trouvé aucun programme officiel de Kick qui paie les clippeurs (vérifié le 2 décembre 2026). Les vues qui paient sont en général sur TikTok, YouTube Shorts, Instagram Reels, X ou Facebook, là où vous publiez.",
            'Pour clipper des VODs Kick sous Windows (page en anglais) : <a href="/kick-clipping-tool/" hreflang="en">outil de clipping Kick</a>.',
        ]),
        ("Une méthode qui fait gagner du temps", [
            ("ol", ["Rejoignez une campagne et lisez le brief : qui clipper, où publier, durée, tags.",
                    "Collez le lien de la VOD du créateur dans Unclipped.",
                    "Repérez les moments sans clip Twitch, sur toute la VOD, y compris les dernières heures.",
                    "Exportez-les en MP4 vertical ou en timeline pour votre logiciel.",
                    "Montez, sous-titrez, publiez, puis soumettez vos liens à la campagne."]),
            ("img", "export", "L’export des moments depuis Unclipped en MP4 vertical."),
        ]),
        ("Les pièges à éviter", [
            ("ul", ["Les campagnes qui demandent de payer avant de pouvoir gagner.",
                    "Les règles non lues : un post qui ne respecte pas le brief peut ne pas être payé.",
                    "Clipper sans autorisation : vos comptes peuvent être supprimés.",
                    "Les promesses de revenus garantis : aucun outil ni aucune campagne ne peut promettre des vues."]),
            'Commencez par <a href="/fr/guide-clipping/">le guide complet du clipping</a>, ou découvrez <a href="/fr/">Unclipped</a>.',
        ]),
    ],
    faq=[
        ("Combien gagne un clippeur pour 1 000 vues ?", "Ça dépend de la campagne. Content Rewards indiquait un taux médian affiché de 1,0875 $ pour 1 000 vues en novembre 2026, puis 1,00 $ lors de mises à jour. Ce sont des taux affichés, pas des gains."),
        ("Content Rewards fait-il partie de Whop ?", "Content Rewards dit être géré par Content Rewards Inc., indépendant de Whop, et que Whop traite les paiements."),
        ("Kick paie-t-il les clippeurs ?", "Nous n’avons trouvé aucun programme officiel de Kick qui paie les clippeurs (vérifié le 2 décembre 2026)."),
        ("Unclipped me paie-t-il ou garantit-il des revenus ?", "Non. Unclipped est un outil pour trouver et exporter des moments. Il ne paie pas les clippeurs et ne garantit pas de vues."),
    ],
    neighbours=["/fr/guide-clipping/", "/fr/"],
)

FR_HOME_FAQ = [
    ("Est-ce que quelque chose est envoyé en ligne ?", "Non. L’analyse tourne sur votre PC, et vos liens, moments et exports y restent. L’appli se connecte seulement à Twitch, Kick, YouTube, GitHub et Freemius."),
    ("Windows uniquement ?", "Oui, pour l’instant. Il n’y a pas de version Mac ou Linux."),
    ("Que veut dire « No Twitch clips yet » ?", "Quand vous analysez une VOD, Unclipped vérifie les clips qui existent déjà sur Twitch. Un moment marqué No Twitch clips yet n’en avait aucun à ce moment-là. Seuls les clips Twitch sont comptés, et les comptes sont des minimums."),
    ("Ça marche avec Kick ?", "Oui."),
    ("Faut-il un abonnement ?", "Non. Pro se paie une seule fois, et la version gratuite ne demande pas de compte."),
    ("Puis-je utiliser Pro sur deux PC ?", "Oui. Une licence Pro fonctionne sur 2 PC en même temps."),
    ("Remboursement ?", "Remboursement sous 14 jours : écrivez-nous dans les 14 jours suivant l’achat et vous êtes remboursé via Freemius."),
]
