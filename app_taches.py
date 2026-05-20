import json

fichier = "Taches.json"

class Tache :
    def __init__(self, tache):
        self.Tache = tache

    def __str__(self):
        return self.Tache
    

    def lire(self):
        with open(fichier, "r") as f:
            return json.load(f)

    def ecrire(self, tache):
        with open(fichier, "w") as f:
            json.dump(tache, f, indent = 4)

    def ajouter_tache(self):
        donnees = self.lire()

        if self.Tache not in donnees:
            donnees.append(self.Tache)
            self.ecrire(donnees)
            return True

        else:
            print(f"la tache {self.Tache} existe déja")
            return False

    def supprimer_tache(self):

        donnees = self.lire()
        if self.Tache in donnees:
            donnees.remove(self.Tache)
            self.ecrire(donnees)
            return True

        else:
            print("cette tache n'existe pas")
            return False

    def afficher_les_taches(self):
        donnees = self.lire()
        for i in donnees:
            print(i)


taches = Tache("faire des exercices")

taches.ajouter_tache()
taches.afficher_les_taches()