from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.views.decorators.http import require_http_methods
from .models import Note, Absence, EmploiDuTemps, Discipline, Message, Etudiant, Professeur, Cours
from django.db.models import F
from django.contrib.auth import logout
User = get_user_model()

# Déconnexion sécurisée
@require_http_methods(["GET", "POST"])#Cette vue n'accepte que les requêtes GET et POST.
@login_required #Empêche l’accès à la vue si l’utilisateur n’est pas connecté.
def deconnexion(request):
    logout(request) #C’est la fonction de Django qui déconnecte l’utilisateur courant
    return redirect('home') #Une fois déconnecté, l’utilisateur est redirigé vers la page d’accueil 

# Page d'accueil
def home(request):
    return render(request, 'home.html') #Elle utilise la fonction render pour afficher la page HTML nommée 'home.html'.

# Connexions
class StudentLoginView(LoginView):
    template_name = 'registration/login_student.html'
    def get_success_url(self):  # Template personnalisé pour la connexion des étudiants

        return reverse('dashboard') # URL vers laquelle l’étudiant sera redirigé après connexion réussie

class ProfessorLoginView(LoginView):
    template_name = 'registration/login_professor.html'
    def get_success_url(self):
        return reverse('dashboard')

class AdminLoginView(LoginView):
    template_name = 'registration/login_admin.html'
    def get_success_url(self):
        return reverse('dashboard')

# Tableau de bord
@login_required
def dashboard(request):
    user = request.user
    if hasattr(user, 'etudiant'): #verifie si user et etudiant et affiche ka page dashbo etudn
        return render(request, 'core/dashboard_etudiant.html', {'etudiant': user.etudiant})
    elif hasattr(user, 'professeur') or getattr(user, 'is_professor', False): #verifie si lobjket existe ou pas 
        cours = Cours.objects.filter(professeur=user.professeur)
        return render(request, 'core/dashboard_prof.html', {'professeur': user.professeur, 'cours': cours})
    elif user.is_staff:
        return render(request, 'core/dashboard_admin.html', {
            'total_users': User.objects.count(),
            'total_students': Etudiant.objects.count(),
            'total_professors': Professeur.objects.count(),
        })
    return redirect('home')

# Vues étudiant
@login_required
def notes_etudiant(request):
    etudiant = request.user.etudiant
    notes = Note.objects.filter(etudiant=etudiant) #recupere toute les ntes
    return render(request, 'core/notes_etudiant.html', {'notes': notes})

@login_required
def absences_etudiant(request):
    etudiant = request.user.etudiant
    absences = Absence.objects.filter(etudiant=etudiant)
    return render(request, 'core/absences_etudiant.html', {'absences': absences})

@login_required
def emploi_etudiant(request):
    etudiant = request.user.etudiant
    emploi = EmploiDuTemps.objects.filter(niveau=etudiant.niveau).first() #Si plusieurs emplois du temps existent pour ce niveau, tu prends seulement le premier.
    return render(request, 'core/emploi_etudiant.html', {'emploi': emploi})

@login_required
def discipline_etudiant(request):
    etudiant = request.user.etudiant
    discipline = Discipline.objects.filter(etudiant=etudiant)
    return render(request, 'core/discipline_etudiant.html', {'discipline': discipline})

@login_required
def messages_etudiant(request):
    etudiant = request.user.etudiant
    messages = Message.objects.filter(etudiant=etudiant)
    return render(request, 'core/messages_etudiant.html', {'messages': messages})

# Professeur : Ajouter un cours (avec upload fichier)
@login_required
def ajouter_cours(request):
    if not hasattr(request.user, 'professeur'):
        return redirect('dashboard')

    professeur = request.user.professeur

    if request.method == 'POST':
        titre = request.POST.get('titre')
        matiere = request.POST.get('matiere')  
        fichier = request.FILES.get('fichier')

        if not titre or not matiere or not fichier:
            return render(request, 'core/ajouter_cours.html', {
                'error': "Tous les champs sont obligatoires.",
            })

        Cours.objects.create(
            professeur=professeur,
            titre=titre,
            matiere=matiere,
            fichier=fichier,
            niveau=professeur.matiere
        )

        return redirect('dashboard')

    return render(request, 'core/ajouter_cours.html')


# Professeur : Ajouter une note


@login_required
def ajouter_note(request):
    if not hasattr(request.user, 'professeur'):
        return redirect('dashboard')

    professeur = request.user.professeur
    cours_professeur = Cours.objects.filter(professeur=professeur)

    etudiant_id = ''
    cours_id = ''
    valeur = ''
    error = ''

    if request.method == 'POST':
        etudiant_id = request.POST.get('etudiant', '')
        cours_id = request.POST.get('cours', '')
        valeur = request.POST.get('valeur', '')

        if not etudiant_id or not cours_id or not valeur:
            error = "Tous les champs sont obligatoires."
        else:
            try:
                etudiant = Etudiant.objects.get(id=etudiant_id)
                cours = Cours.objects.get(id=cours_id)
            except (Etudiant.DoesNotExist, Cours.DoesNotExist):
                error = "Étudiant ou cours invalide."
            else:
                Note.objects.create(etudiant=etudiant, cours=cours, valeur=valeur)
                return redirect('dashboard')

    etudiants = Etudiant.objects.all()
    return render(request, 'core/ajouter_note.html', {
        'etudiants': etudiants,
        'cours': cours_professeur,
        'selected_etudiant': etudiant_id,
        'selected_cours': cours_id,
        'valeur': valeur,
        'error': error,
    })





# Liste des étudiants (professeur uniquement)
@login_required
def liste_etudiants(request):
    if not hasattr(request.user, 'professeur'):
        return redirect('dashboard')

    etudiants = Etudiant.objects.all()
    return render(request, 'core/liste_etudiants.html', {'etudiants': etudiants})


@login_required
def cours_list(request):
    cours = Cours.objects.all()
    return render(request, 'cours_list.html', {'cours': cours})

@login_required
def liste_matieres(request):
    matieres = Cours.objects.values_list('matiere', flat=True).distinct()
    # On filtre pour enlever les matières vides ou None
    matieres = [m for m in matieres if m]
    return render(request, 'core/liste_matieres.html', {'matieres': matieres})

@login_required
def cours_etudiant(request, matiere):
    cours = Cours.objects.filter(matiere=matiere)
    return render(request, 'core/cours_etudiant.html', {'cours_list': cours, 'matiere': matiere})

