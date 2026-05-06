# Exercice 1 — Nombres premiers jusqu'à 100

##  Objectif
Afficher tous les nombres premiers entre 2 et 100 en utilisant des boucles.

---

##  Méthode
Un nombre premier est divisible uniquement par 1 et lui-même.  
On teste chaque nombre de 2 à 100 avec une boucle interne.

---

##  Code Python

```python
print("Nombres premiers jusqu'à 100 :")

for n in range(2, 101):
    est_premier = True

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            est_premier = False
            break

    if est_premier:
        print(n)
