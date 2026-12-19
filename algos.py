"""
TP Le Labyrinthe hanté — algorithmes de plus court chemin.
=========================================================

C'EST LE SEUL FICHIER QUE VOUS DEVEZ MODIFIER.
Remplacez chaque « raise NotImplementedError » par votre code.
Vérifiez votre travail avec :   python tests_algos.py
Puis jouez :                    python jeu.py

La carte est une grille : grille[ligne][colonne] contient un caractère.
Une case est repérée par un tuple (ligne, colonne).

    '#'  mur (infranchissable)
    '.'  sol        coût 1
    'h'  herbe      coût 2
    'b'  boue       coût 5
    '~'  eau        coût 10

Le coût d'un déplacement est le coût de la case dans laquelle on ENTRE.
Le coût d'un chemin [c0, c1, ..., cn] vaut donc cout(c1) + ... + cout(cn).
"""

import heapq
from collections import deque, namedtuple

MUR = "#"

COUTS = {
    ".": 1,
    "h": 2,
    "b": 5,
    "~": 10,
    "P": 1,
    "F": 1,
    "S": 1,
    "o": 1,
}

# Les 4 directions : haut, bas, gauche, droite.
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# Résultat renvoyé par chaque algorithme :
#   chemin   : liste de cases de depart à arrivee (incluses), [] si aucun chemin
#   explores : liste des cases dans l'ordre où l'algorithme les a TRAITÉES
#              (sorties de la file / du tas). Sert à l'animation et aux statistiques.
#   cout     : coût total du chemin (float('inf') si aucun chemin)
# Exemple : return Resultat(chemin, explores, 12)
Resultat = namedtuple("Resultat", ["chemin", "explores", "cout"])


# ---------------------------------------------------------------------------
# Fonctions fournies
# ---------------------------------------------------------------------------


def cout_chemin(grille, chemin):
    """Coût total d'un chemin (fourni)."""
    if not chemin:
        return float("inf")
    return sum(cout(grille, c) for c in chemin[1:])


def dans_grille(grille, case):
    """Vrai si la case est à l'intérieur de la grille (fourni)."""
    l, c = case
    return 0 <= l < len(grille) and 0 <= c < len(grille[0])


# ---------------------------------------------------------------------------
# Partie 1 — la grille vue comme un graphe
# ---------------------------------------------------------------------------


def cout(grille, case):
    """Renvoie le coût pour ENTRER dans la case (utilisez le dictionnaire COUTS)."""
    ligne, colonne = case
    symbole = grille[ligne][colonne]
    return COUTS[symbole]


def voisins(grille, case):
    """Renvoie la liste des cases voisines franchissables (haut, bas, gauche, droite).

    Une voisine doit être dans la grille et ne pas être un mur.
    """
    resultat = []

    ligne, colonne = case

    for dl, dc in DIRECTIONS:
        voisin = (ligne + dl, colonne + dc)

        if dans_grille(grille, voisin):
            l, c = voisin

            if grille[l][c] != MUR:
                resultat.append(voisin)

    return resultat


def reconstruire_chemin(parents, depart, arrivee):
    """Reconstruit le chemin depart -> arrivee."""

    chemin = []

    if arrivee != depart and arrivee not in parents:
        return []

    case = arrivee

    while case != depart:
        chemin.append(case)
        case = parents[case]

    chemin.append(depart)

    chemin.reverse()

    return chemin


# ---------------------------------------------------------------------------
# Partie 2 — BFS et Dijkstra
# ---------------------------------------------------------------------------


def bfs(grille, depart, arrivee):
    """Parcours en largeur : trouve le chemin avec le moins de CASES (ignore les coûts).

    Utilisez une deque (file) : file.append(x) / file.popleft().
    Ajoutez chaque case à `explores` au moment où vous la sortez de la file.
    Le coût du chemin trouvé se calcule avec cout_chemin(grille, chemin).
    """
    file = deque([depart])

    parents = {}
    visites = {depart}
    explores = []

    while file:
        case = file.popleft()
        explores.append(case)

        if case == arrivee:
            chemin = reconstruire_chemin(parents, depart, arrivee)
            return Resultat(chemin, explores, cout_chemin(grille, chemin))

        for voisin in voisins(grille, case):
            if voisin not in visites:
                visites.add(voisin)
                parents[voisin] = case
                file.append(voisin)

    return Resultat([], explores, float("inf"))


def dijkstra(grille, depart, arrivee):
    """Dijkstra : trouve le chemin de coût total minimal.

    Utilisez un tas binaire : heapq.heappush(tas, (distance, case)) et
    distance, case = heapq.heappop(tas).
    Attention : une même case peut être plusieurs fois dans le tas ;
    ignorez-la si elle a déjà été traitée.
    Arrêtez-vous dès que l'arrivée sort du tas.
    """
    tas = []
    heapq.heappush(tas, (0, depart))

    distances = {depart: 0}
    parents = {}
    traites = set()
    explores = []

    while tas:
        distance, case = heapq.heappop(tas)

        if case in traites:
            continue

        traites.add(case)
        explores.append(case)

        if case == arrivee:
            break

        for voisin in voisins(grille, case):
            nouveau_cout = distance + cout(grille, voisin)

            if nouveau_cout < distances.get(voisin, float("inf")):
                distances[voisin] = nouveau_cout
                parents[voisin] = case
                heapq.heappush(tas, (nouveau_cout, voisin))

    if arrivee not in traites:
        return Resultat([], explores, float("inf"))

    chemin = reconstruire_chemin(parents, depart, arrivee)

    return Resultat(chemin, explores, distances[arrivee])


# ---------------------------------------------------------------------------
# Partie 3 — A*
# ---------------------------------------------------------------------------


def manhattan(a, b):
    """Distance de Manhattan entre deux cases."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grille, depart, arrivee, h=manhattan, poids=1.0):
    """A* : comme Dijkstra, mais le tas est trié par f(n) = g(n) + poids * h(n, arrivee).

    g(n) = coût du meilleur chemin connu de depart à n (comme dist dans Dijkstra).
    poids = 1 : heuristique normale ; poids = 3 : heuristique « gonflée » (partie bonus).
    """
    tas = []

    g_scores = {depart: 0}
    parents = {}
    traites = set()
    explores = []

    priorite = poids * h(depart, arrivee)
    heapq.heappush(tas, (priorite, h(depart, arrivee), depart))

    while tas:
        f, estimation, case = heapq.heappop(tas)

        if case in traites:
            continue

        traites.add(case)
        explores.append(case)

        if case == arrivee:
            chemin = reconstruire_chemin(parents, depart, arrivee)
            return Resultat(chemin, explores, g_scores[arrivee])

        for voisin in voisins(grille, case):
            nouveau_g = g_scores[case] + cout(grille, voisin)

            if nouveau_g < g_scores.get(voisin, float("inf")):
                g_scores[voisin] = nouveau_g
                parents[voisin] = case

                nouveau_h = h(voisin, arrivee)
                nouveau_f = nouveau_g + poids * nouveau_h

                heapq.heappush(tas, (nouveau_f, nouveau_h, voisin))

    return Resultat([], explores, float("inf"))


# Table utilisée par le jeu et le banc d'essai (ne pas modifier).
ALGORITHMES = {
    "BFS": bfs,
    "Dijkstra": dijkstra,
    "A*": astar,
}
