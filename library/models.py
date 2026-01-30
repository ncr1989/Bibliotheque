from django.db import models

class Author(models.Model):
    id = models.AutoField(primary_key=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)


class Theme(models.Model):
    nom_theme = models.CharField(max_length=100)

class Ouvrage(models.Model):
    caution = models.FloatField
    titre = models.CharField(max_length=100)
    anneePublication = models.DateField()

class Livre(models.Model):
    isbn = models.IntegerField()

class Revue(models.Model):
    numeroVolume = models.IntegerField()
    dateDeParution = models.DateField()

class Exemplaire(models.Model):
    codeBarre= models.IntegerField()

class Addresse(models.Model):
    numero = models.IntegerField()
    rue = models.CharField(max_length=100)

class Emplacement(models.Model):
    niveau = models.IntegerField()
    numeroTravee = models.IntegerField()
    nuemroEtagere = models.IntegerField()

class Categorie(models.Model):
    attribute = models.CharField(max_length=100)

class Emprunt(models.Model):
    dateDebut = models.DateTimeField()
    dateFin = models.DateTimeField()

class Utilisateur(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    caution = models.FloatField()
    telephone = models.IntegerField()
    addresse = models.ForeignKey(Addresse, on_delete=models.CASCADE)



class Enseignant(models.Model):
    nomDepartement = models.CharField(max_length=100)


class Bibliothecaire(models.Model):
    matricule = models.IntegerField()

class Etudiants(models.Model):
    anneeUniversitaire = models.DateTimeField()
    numeroEtudiant = models.IntegerField()







