taches = []


def ajouter_tache(titre):
    tache={"titre":titre,"terminee":False}
    taches.append(tache)
    


ajouter_tache("Réviser le cours de C#")
ajouter_tache("Créer le README du projet")
print(taches)