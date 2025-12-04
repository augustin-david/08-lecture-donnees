"""Module pour la lecture et l'analyse de données numériques depuis un fichier CSV."""

#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    with open(filename, mode='r', encoding='utf8') as f:
        for line in f:
            numbers = [int(x) for x in line.strip().split(';')]
            l.append(numbers)
    f.close()
    return l

def get_list_k(data, k):
    """retourne le k-ème élément de la liste de listes
    
    Args:
        data (list): liste de listes
        k (int): index
    
    Returns:
        list: la k-ème liste
    """
    if k < len(data):
        return data[k]
    return []

def get_first(l):
    """retourne le premier élément d'une liste
    
    Args:
        l (list): liste
    
    Returns:
        int: le premier élément
    """
    return l[0]

def get_last(l):
    """retourne le dernier élément d'une liste
    
    Args:
        l (list): liste
    
    Returns:
        int: le dernier élément
    """
    n = len(l)
    return l[n-1]

def get_max(l):
    """retourne le maximum d'une liste
    
    Args:
        l (list): liste de nombres
    
    Returns:
        int: le maximum
    """
    if not l:
        return None
    return max(l)

def get_min(l):
    """retourne le minimum d'une liste
    
    Args:
        l (list): liste de nombres
    
    Returns:
        int: le minimum
    """
    if not l:
        return None
    return min(l)

def get_sum(l):
    """retourne la somme des éléments d'une liste
    
    Args:
        l (list): liste de nombres
    
    Returns:
        int: la somme
    """
    s=0
    for elem in l:
        s+=elem
    return s


#### Fonction principale


def main():
    """Fonction principale qui teste les fonctions de lecture et d'analyse de données."""
    liste=read_data(FILENAME)
    k = 10
    liste_k = get_list_k(liste, k)
    print(get_list_k(liste, k))
    print(get_first(liste_k))
    print(get_last(liste_k))
    print(get_max(liste_k))
    print(get_min(liste_k))
    print(get_sum(liste_k))
    # data = read_data(FILENAME)
    # for i, l in enumerate(data):
    #     print(i, l)
    # k = 37
    # print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()
