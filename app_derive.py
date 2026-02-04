import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time

# Configuration de la page
st.set_page_config(page_title="Simulation de Dérive Génétique", layout="wide")

st.title("🧬 Simulation de la dérive génétique")
st.write("Ce simulateur illustre comment la fréquence allélique change par pur hasard dans des populations de tailles différentes.")

# --- BARRE LATÉRALE (Paramètres) ---
st.sidebar.header("Paramètres de la simulation")

freq_initiale = st.sidebar.slider("Fréquence initiale de l'allèle A", 0.01, 0.99, 0.50, 0.01)
taille_pop = st.sidebar.slider("Taille de la population (N)", 5, 1000, 50, 5)
nb_populations = st.sidebar.slider("Nombre de populations", 1, 50, 10)
nb_generations = st.sidebar.slider("Nombre de générations", 20, 500, 100)
vitesse = st.sidebar.select_slider("Vitesse de l'animation", options=["Tortue", "Normale", "Lièvre"], value="Normale")

vitesse_map = {"Tortue": 0.1, "Normale": 0.05, "Lièvre": 0.01}

# --- LOGIQUE DE SIMULATION ---
if st.sidebar.button("🚀 Lancer la simulation"):
    # Initialisation des données
    # On multiplie par 2 pour une population diploïde (2N allèles)
    frequences = np.zeros((nb_generations + 1, nb_populations))
    frequences[0, :] = freq_initiale

    # Conteneur pour le graphique Streamlit
    placeholder = st.empty()
    
    # Barre de progression
    progression = st.progress(0)

    # Calcul et affichage progressif (Animation)
    for gen in range(1, nb_generations + 1):
        for pop in range(nb_populations):
            p_prec = frequences[gen - 1, pop]
            
            # Si l'allèle est fixé (0 ou 1), il ne change plus
            if p_prec <= 0 or p_prec >= 1:
                frequences[gen, pop] = p_prec
            else:
                # Tirage binomial (Loi de Wright-Fisher)
                nb_A = np.random.binomial(2 * taille_pop, p_prec)
                frequences[gen, pop] = nb_A / (2 * taille_pop)

        # Mise à jour du graphique en temps réel
        fig, ax = plt.subplots(figsize=(10, 5))
        x_axis = np.arange(gen + 1)
        
        for i in range(nb_populations):
            ax.plot(x_axis, frequences[:gen + 1, i], lw=1.5, alpha=0.7)
        
        ax.set_xlim(0, nb_generations)
        ax.set_ylim(0, 1)
        ax.set_xlabel("Générations")
        ax.set_ylabel("Fréquence de l'allèle A")
        ax.set_title(f"Évolution de {nb_populations} populations (N={taille_pop})")
        ax.grid(True, linestyle='--', alpha=0.6)
        
        # Affichage dans Streamlit
        placeholder.pyplot(fig)
        plt.close(fig) # Libérer la mémoire
        
        # Mise à jour de la barre de progression
        progression.progress(gen / nb_generations)
        
        # Petit délai pour l'effet visuel
        time.sleep(vitesse_map[vitesse])

    st.success("Simulation terminée !")
    
    # Statistiques finales
    fixes_A = np.sum(frequences[-1, :] == 1)
    fixes_a = np.sum(frequences[-1, :] == 0)
    st.info(f"Résultat final : {fixes_A} populations ont fixé l'allèle A, {fixes_a} l'ont perdu.")

else:
    st.info("Ajustez les paramètres à gauche et cliquez sur le bouton pour démarrer.")