import manhattan_module as mm

def main():
    fisier_intrare = 'input.txt'
    
    print(f"--- Citire date din '{fisier_intrare}' ---")
    vector1, vector2 = mm.citeste_vectori(fisier_intrare)
    
    if vector1 and vector2:
        print(f"Vector 1: {vector1}")
        print(f"Vector 2: {vector2}\n")
        
        try:
            # Calcul manual
            dist_manuala = mm.distanta_manhattan_manuala(vector1, vector2)
            print(f"Distanța Manhattan (Calcul Manual): {dist_manuala:.4f}")
            
            # Calcul SciPy
            dist_scipy = mm.distanta_manhattan_scipy(vector1, vector2)
            print(f"Distanța Manhattan (SciPy cityblock): {dist_scipy:.4f}")
            
            # Verificam daca rezultatele coincid
            if abs(dist_manuala - dist_scipy) < 1e-9:
                print("\nAmbele metode au returnat același rezultat.")
                
        except ValueError as e:
            print(f"Eroare la calcul: {e}")

if __name__ == "__main__":
    main()