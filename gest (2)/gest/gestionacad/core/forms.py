from django import forms
from .models import Note
from .models import Cours
class NoteForm(forms.ModelForm):
    class Meta:
        model = Note #modele est une note et voila ces champs
        fields = ['etudiant', 'cours', 'valeur']


class CoursForm(forms.ModelForm):
    class Meta:
        model = Cours
        fields = ['titre', 'matiere', 'niveau', 'fichier']

