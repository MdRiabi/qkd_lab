Le script est divisé en fonctions qui correspondent exactement aux étapes théoriques du protocole BB84 :

1. Préparation (Alice) : 
alice_preparation
Alice génère une séquence de bits aléatoires (0 ou 1).
Elle choisit au hasard une base pour chaque bit : Rectiligne (+) ou Diagonale (x).
2. Interception (Ève - Optionnel) : 
eve_interception
Simule une attaque de type "Mesure et Répétion".
Ève intercepte les photons d'Alice, les mesure dans des bases choisies au hasard, puis envoie ses résultats à Bob.
Note : Cette étape introduit inévitablement des erreurs si Ève choisit la mauvaise base.
3. Mesure (Bob) : 
bob_measurement
Bob reçoit les photons (ceux d'Alice ou ceux réémis par Ève).
Il choisit ses propres bases de mesure au hasard. Si sa base correspond à celle utilisée pour l'émission, il lit le bon bit (en l'absence d'espion).
4. Tamisage (Sifting) : 
sifting
Alice et Bob comparent publiquement leurs bases (mais pas les bits !).
Ils ne gardent que les bits pour lesquels ils ont utilisé la même base. C'est la "clé filtrée".
5. Estimation de l'erreur (QBER) : 
error_estimation
Ils comparent un petit échantillon de leur clé filtrée pour calculer le Taux d'Erreur Quantique (QBER).
Seuil de détection : Si le taux d'erreur dépasse 11%, ils considèrent qu'Ève a espionné et abandonnent la clé (ABORT).
6. Amplification de la confidentialité : 
privacy_amplification
Si la clé est sûre, ils utilisent une fonction de hachage (SHA-256) pour transformer la clé filtrée en une clé finale plus courte mais totalement secrète, rendant toute information partielle interceptée par Ève inutile.
7. Visualisation : 
visualize_sifting
Génère un graphique matplotlib montrant les bits d'Alice, les bases utilisées par Alice et Bob, et les bits conservés (entourés en rouge).




. Configuration initiale
KEY_LENGTH = 30 : On définit combien de photons Alice va envoyer au début.
Note : Avec 30, le graphique est lisible. Si vous mettez 2000, vous aurez des statistiques beaucoup plus précises sur le taux d'erreur.
2. Étape 1 : Alice prépare les photons
Elle appelle 
alice_preparation
. Alice génère ses bits secrets et choisit ses bases (horizontale/verticale ou diagonale) pour "encoder" ses photons.
3. Étape 2 : L'espionnage (Optionnel)
C'est ici que le script simule l'interception d'Ève via 
eve_interception
.
Ève mesure les photons d'Alice (ce qui les perturbe forcément) avant de les renvoyer à Bob.
4. Étape 3 : Bob mesure les photons
Bob reçoit les photons (qui ont pu être modifiés par Ève) et utilise ses propres bases choisies au hasard pour les lire via 
bob_measurement
.
5. Étape 4 : Le Tamisage (Sifting)
C'est le moment où Alice et Bob se parlent sur un canal classique (non sécurisé) pour comparer leurs bases (pas leurs bits !).
La fonction 
sifting
 ne garde que les bits où ils ont utilisé la même base.
6. Étape 5 : Visualisation Graphique
visualize_sifting
 génère la fenêtre Matplotlib qui vous montre visuellement quels bits ont été gardés (entourés en rouge) et si les bases d'Alice et Bob correspondaient.
7. Étape 6 : Détection de l'espion (QBER)
error_estimation
 calcule le taux d'erreur. Si le taux est trop élevé (généralement > 11%), cela signifie qu'une mesure (celle d'Ève) a perturbé les photons.
8. Étape 7 : Conclusion et Clé Finale
Le script affiche si la clé est jetée (alerte espion) ou validée.
Si elle est validée, il appelle 
privacy_amplification
 pour transformer les bits restants en une clé secrète ultra-sécurisée via un hachage SHA-256.
