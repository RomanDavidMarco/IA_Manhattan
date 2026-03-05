"""
Modul: Calcul distanta Manhattan.
Include citire din fisier si calcul manual/SciPy.
"""

from scipy.spatial.distance import cityblock

def citeste_vectori(nume_fisier):
    """
    Citeste 2 vectori dintr-un fisier text.
    :param nume_fisier: Calea fisierului.
    :return: Tuplu cu 2 liste de float-uri (v1, v2).
    """
    try:
        with open(nume_fisier, 'r') as f:
            linii = f.readlines()
            if len(linii) < 2:
                raise ValueError("Fisierul necesita minim 2 linii cu vectori.")
            
            # Conversie string -> float
            v1 = [float(x.strip()) for x in linii[0].split(',')]
            v2 = [float(x.strip()) for x in linii[1].split(',')]
            
            return v1, v2
    except FileNotFoundError:
        print(f"Eroare: Fisierul '{nume_fisier}' lipseste.")
        return None, None

def distanta_manhattan_manuala(v1, v2):
    """
    Calcul manual distanta Manhattan.
    :param v1, v2: Liste de numere.
    :return: Distanta (float).
    """
    if len(v1) != len(v2):
        raise ValueError("Vectorii trebuie sa aiba aceeasi dimensiune.")
    
    # Suma diferentelor absolute
    distanta = sum(abs(a - b) for a, b in zip(v1, v2))
    return distanta

def distanta_manhattan_scipy(v1, v2):
    """
    Calcul distanta Manhattan via SciPy (cityblock).
    :param v1, v2: Liste de numere.
    :return: Distanta (float).
    """
    if len(v1) != len(v2):
        raise ValueError("Vectorii trebuie sa aiba aceeasi dimensiune.")
    
    return cityblock(v1, v2)