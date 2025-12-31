# bb84_simulation.py

import numpy as np
import hashlib
import matplotlib.pyplot as plt

def alice_preparation(key_length):
    
    print(f"Alice prépare une séquence de {key_length} bits.")
    
   
    alice_raw_key = np.random.randint(2, size=key_length)
    
    
    alice_bases = np.random.randint(2, size=key_length)
    
    print("Clé brute d'Alice : ", alice_raw_key)
    print("Bases d'Alice (0=Rectiligne, 1=Diagonale) : ", alice_bases)
    
    return alice_raw_key, alice_bases



def bob_measurement(alice_raw_key, alice_bases):
    
    print("\nBob reçoit les photons et choisit ses bases de mesure...")
    
    
    bob_bases = np.random.randint(2, size=len(alice_raw_key))
    print("Bases de Bob (0=Rectiligne, 1=Diagonale) : ", bob_bases)
    
    # 2. Bob mesure chaque photon
    bob_measured_key = []
    for i in range(len(alice_raw_key)):
        # Si Bob a choisi la même base qu'Alice
        if alice_bases[i] == bob_bases[i]:
            # Il mesure le bit correct
            bob_measured_key.append(alice_raw_key[i])
        # Sinon, s'il a choisi une base différente
        else:
            # Le résultat est aléatoire (50/50)
            bob_measured_key.append(np.random.randint(2))
            
    print("Clé mesurée par Bob : ", np.array(bob_measured_key))
    
    return bob_measured_key, bob_bases


def sifting(alice_key, alice_bases, bob_bases):
    
    print("\n--- Étape de Tamisage (Sifting) ---")
    print("Alice et Bob comparent leurs bases sur un canal public.")
    
    sifted_key = []
    kept_indices = []
    
    for i in range(len(alice_bases)):
        # Si les bases sont identiques
        if alice_bases[i] == bob_bases[i]:
            # On garde le bit d'Alice (qui est le même que celui de Bob ici)
            sifted_key.append(alice_key[i])
            kept_indices.append(i)
            
    print(f"Sur {len(alice_key)} bits, ils en ont gardé {len(sifted_key)}.")
    print("Clé filtrée (sifted key) : ", np.array(sifted_key))
    
    return np.array(sifted_key), kept_indices



def eve_interception(alice_raw_key, alice_bases):
    
    print("\n--- ATTENTION ! Ève intercepte les photons ! ---")
    print("Ève choisit ses bases de mesure...")
    
    # 1. Ève génère sa propre séquence de bases aléatoires
    eve_bases = np.random.randint(2, size=len(alice_raw_key))
    
    # 2. Ève mesure chaque photon
    eve_measured_key = []
    for i in range(len(alice_raw_key)):
        # Si Ève a choisi la même base qu'Alice
        if alice_bases[i] == eve_bases[i]:
            # Elle mesure le bit correct
            eve_measured_key.append(alice_raw_key[i])
        # Sinon, son résultat est aléatoire
        else:
            eve_measured_key.append(np.random.randint(2))
            
    print("Clé mesurée par Ève : ", np.array(eve_measured_key))
    
    # LA CORRECTION EST ICI : on renvoie les deux valeurs
    return eve_measured_key, eve_bases







def error_estimation(alice_sifted_key, bob_sifted_key, sample_percentage=0.3):
    
    print("\n--- Estimation du Taux d'Erreur (QBER) ---")
    key_length = len(alice_sifted_key)
    
    if key_length == 0:
        return 100.0, "ABORT" # Pas de clé, on ne peut pas continuer

    # Déterminer la taille de l'échantillon
    sample_size = max(1, int(key_length * sample_percentage))
    
    # Choisir aléatoirement des indices à comparer
    sample_indices = np.random.choice(key_length, sample_size, replace=False)
    
    # Extraire les échantillons des clés
    alice_sample = alice_sifted_key[sample_indices]
    bob_sample = bob_sifted_key[sample_indices]
    
    # Compter les erreurs
    errors = np.sum(alice_sample != bob_sample)
    
    # Calculer le taux d'erreur
    qber = (errors / sample_size) * 100
    
    print(f"Échantillon comparé ({sample_size} bits) : Alice={alice_sample}, Bob={bob_sample}")
    print(f"Nombre d'erreurs trouvées : {errors} / {sample_size}")
    print(f"Taux d'erreur quantique (QBER) : {qber:.2f}%")
    
    # Définir un seuil de tolérance (généralement entre 10% et 15%)
    THRESHOLD = 11.0 
    
    if qber > THRESHOLD:
        decision = "ABORT"
    else:
        decision = "CONTINUE"
        
    return qber, decision





def privacy_amplification(sifted_key, final_key_length=256):
    
    print("\n--- Amplification de Confidentialité ---")
    print(f"Transformation de la clé de {len(sifted_key)} bits en une clé finale de {final_key_length} bits...")
    
    # Convertir le tableau NumPy en une chaîne d'octets, ce qui est nécessaire pour le hachage
    key_as_bytes = sifted_key.tobytes()
    
    # Utiliser SHA-256, qui produit un hachage de 256 bits (32 octets)
    hasher = hashlib.sha256()
    hasher.update(key_as_bytes)
    
    final_key = hasher.hexdigest() # Le résultat est une chaîne hexadécimale
    
    print("Clé secrète finale (hachée) : ", final_key)
    
    return final_key





def visualize_sifting(alice_key, alice_bases, bob_bases, kept_indices):
    """
    Crée un graphique pour visualiser l'étape de tamisage.
    
    Args:
        alice_key (np.array): La clé brute d'Alice.
        alice_bases (np.array): Les bases d'Alice.
        bob_bases (np.array): Les bases de Bob.
        kept_indices (list): Les indices des bits qui ont été gardés.
    """
    print("\n--- Génération du graphique de visualisation ---")
    
    # Création de la figure et des axes
    fig, ax = plt.subplots(figsize=(20, 8))
    
    # Définir les positions sur l'axe des X
    x_positions = np.arange(len(alice_key))
    
    # Tracer la clé d'Alice
    ax.scatter(x_positions, alice_key, color='blue', label='Clé brute d\'Alice', s=100, zorder=3)
    
    # Ajouter les labels pour les bases d'Alice (au-dessus)
    for i, base in enumerate(alice_bases):
        ax.text(i, alice_key[i] + 0.05, '+' if base == 0 else 'x', ha='center', va='bottom', color='blue', fontsize=12)
        
    # Ajouter les labels pour les bases de Bob (en-dessous)
    for i, base in enumerate(bob_bases):
        ax.text(i, alice_key[i] - 0.05, '+' if base == 0 else 'x', ha='center', va='top', color='green', fontsize=12)

    # Mettre en évidence les bits gardés
    kept_key_values = alice_key[kept_indices]
    ax.scatter(kept_indices, kept_key_values, color='red', s=200, facecolors='none', label='Clé Filtrée (Sifted Key)', zorder=4, linewidth=2)
    
    # Configurer le graphique
    ax.set_title('Visualisation du Protocole BB84 - Étape de Tamisage (Sifting)', fontsize=16)
    ax.set_xlabel('Index du Bit', fontsize=12)
    ax.set_ylabel('Valeur du Bit (0 ou 1)', fontsize=12)
    ax.set_yticks([0, 1])
    ax.set_xticks(x_positions)
    ax.grid(True, which='both', linestyle='--', linewidth=0.5)
    ax.legend(loc='upper right')
    
    # Afficher le graphique
    plt.show()







    # --- Point d'entrée principal du script ---
if __name__ == "__main__":
    
    # --- PARAMÈTRES DE LA SIMULATION ---
    KEY_LENGTH = 30  # Longueur de la clé brute initiale. 30 est bien pour la visualisation.
    # Mettez une valeur plus haute (ex: 2000) pour des résultats statistiques plus fiables.
    
    # --- DÉBUT DE LA SIMULATION DU PROTOCOLE BB84 ---
    
    # Étape 1 : Alice prépare la clé brute et les bases
    alice_key, alice_basis = alice_preparation(KEY_LENGTH)
    
    # Étape 2 : Ève intercepte les photons (Scénario avec espionnage)
    # Pour simuler un scénario SANS espion, commentez la ligne ci-dessous
    # et décommentez la ligne suivante.
    intercepted_key, eve_basis = eve_interception(alice_key, alice_basis)
    # intercepted_key = alice_key # Utiliser cette ligne pour un scénario sans espion
    
    # Étape 3 : Bob mesure les photons qu'il reçoit (d'Ève ou d'Alice)
    bob_key, bob_basis = bob_measurement(intercepted_key, eve_basis)
    
    # Étape 4 : Tamisage (Sifting) - Alice et Bob ne gardent que les bits utiles
    final_key, kept_indices = sifting(alice_key, alice_basis, bob_basis)
    
    # Pour la vérification, on crée aussi la clé filtrée de Bob
    bob_sifted_key = np.array(bob_key)[kept_indices]
    
    # Étape 5 : Visualisation du processus de tamisage
    visualize_sifting(alice_key, alice_basis, bob_basis, kept_indices)
    # NOUVELLE ÉTAPE 6 : Estimation de l'erreur QBER et prise de décision
    qber, decision = error_estimation(final_key, bob_sifted_key)
    

    # Étape 7 : Affichage du résultat final et finalisation de la clé si nécessaire
    print("\n--- RÉSULTAT FINAL DE LA SIMULATION ---")
    if decision == "ABORT":
        print("🚨 ALERTE ! Le taux d'erreur est trop élevé. Espionnage détecté. La clé est jetée. 🚨")
    else:
        print("✅ Succès. Le taux d'erreur est normal. La clé peut être utilisée après correction et amplification. ✅")


        # Étape 7A (théorique) : Correction d'erreurs (nous la sautons pour simplifier)
        print("(Étape de correction d'erreurs omise pour la simplicité du lab)")
        
        # Étape 7B : Amplification de confidentialité
        secret_key = privacy_amplification(final_key)
        
        print("\n🔐 PROTocole BB84 TERMINÉ AVEC SUCCÈS ! Alice et Bob partagent une clé secrète. 🔐")




