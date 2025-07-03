from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models.signals import post_save
from django.dispatch import receiver

class User(AbstractUser): #herite de absrtac qui est defini dans sjango
    is_student = models.BooleanField(default=False)
    is_professor = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)

class Etudiant(models.Model):#class defini dans django et etudiant herite de miodels pour creer la table et etudiant et definir cest chaps
    user = models.OneToOneField(User, on_delete=models.CASCADE) #un user pour un etudiant
    matricule = models.CharField(max_length=50)
    niveau = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='etudiants/photos/', null=True, blank=True)
    def __str__(self): 
        return self.user.get_full_name()

class Professeur(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='professeurs/', blank=True, null=True)
    grade = models.CharField(max_length=100, blank=True)
    departement = models.CharField(max_length=100, blank=True)
    telephone = models.CharField(max_length=20, blank=True)
    bureau = models.CharField(max_length=100, blank=True)
    site_web = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    matiere = models.CharField(max_length=100, blank=True)
    def __str__(self): #permet affchage
        return self.user.username

class Cours(models.Model):
    professeur = models.ForeignKey(Professeur, on_delete=models.CASCADE)
    titre = models.CharField(max_length=100)
    matiere = models.CharField(max_length=100)  # Champ texte pour la matière
    niveau = models.CharField(max_length=50)
    fichier = models.FileField(upload_to='cours/')

    def __str__(self):
        return f"{self.matiere} - {self.titre} ({self.niveau})"

class Note(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE)
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE)
    valeur = models.FloatField()

    def __str__(self):
        return f"{self.etudiant.user.username} - {self.cours.titre}: {self.valeur}"

class Absence(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE)
    date = models.DateField()
    justifiee = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.etudiant.user.username} - {self.date}"

class EmploiDuTemps(models.Model):
    niveau = models.CharField(max_length=50)
    fichier = models.FileField(upload_to='emplois/')

    def __str__(self):
        return f"Emploi {self.niveau}"

class Discipline(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE)
    observation = models.TextField()
    date = models.DateField()

    def __str__(self):
        return f"{self.etudiant.user.username} - {self.date}"

class Message(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE)
    contenu = models.TextField()
    date = models.DateTimeField(auto_now_add=True) #date de creation unique et date actele

    def __str__(self):
        return f"{self.etudiant.user.username} - {self.date}"

# Signals pour Etudiant
@receiver(post_save, sender=User) #
def create_etudiant_profile(sender, instance, created, **kwargs):
    if created and instance.is_student:
        Etudiant.objects.create(user=instance, matricule="000000", niveau="N/A")

@receiver(post_save, sender=User)
def save_etudiant_profile(sender, instance, **kwargs):
    if instance.is_student:
        Etudiant.objects.get_or_create(user=instance, defaults={'matricule': '000000', 'niveau': 'N/A'})
