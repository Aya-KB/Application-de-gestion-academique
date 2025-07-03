from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth import get_user_model

from .models import (
    Etudiant,
    Professeur,
    Cours,
    Note,
    Absence,
    EmploiDuTemps,
    Discipline,
    Message,
)

User = get_user_model()

@admin.register(User) #Cela enregistre ton modèle User personnalisé dans l'admin.
class UserAdmin(BaseUserAdmin): #Tu hérites de BaseUserAdmin, car Django utilise déjà cette classe pour gérer l’admin du modèle User
    list_display = ('username', 'email', 'is_student', 'is_professor', 'is_staff')
    list_filter = ('is_student', 'is_professor', 'is_staff')#pour trier les utilisateurs par rôle.
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Rôles personnalisés', {'fields': ('is_student', 'is_professor', 'is_admin')}),
    )

@admin.register(Etudiant)
class EtudiantAdmin(admin.ModelAdmin):
    list_display = ('user', 'matricule', 'niveau')#colonne visible par user
    search_fields = ('matricule', 'user__username') #recherche les etudiant via un champs

@admin.register(Professeur)
class ProfesseurAdmin(admin.ModelAdmin):
    list_display = ('user',)  
    search_fields = ('user__username',)


@admin.register(Cours)
class CoursAdmin(admin.ModelAdmin):
    list_display = ('titre', 'matiere', 'professeur')

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'cours', 'valeur')

@admin.register(Absence)
class AbsenceAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'date', 'justifiee')

@admin.register(EmploiDuTemps)
class EmploiDuTempsAdmin(admin.ModelAdmin):
    list_display = ('niveau', 'fichier')

@admin.register(Discipline)
class DisciplineAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'date')

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'date')
