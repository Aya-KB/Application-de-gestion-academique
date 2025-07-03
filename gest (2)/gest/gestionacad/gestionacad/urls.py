from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from core import views  # importe ta vue dashboard depuis ton app core

# Pour les fichiers statiques et médias
from django.conf import settings
from django.conf.urls.static import static
from pathlib import Path

# Définir BASE_DIR ici pour le static
BASE_DIR = Path(__file__).resolve().parent.parent

# Redirection vers le dashboard par défaut
def root_redirect(request):
    return redirect('dashboard')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),  # page d’accueil
    path('dashboard/', views.dashboard, name='dashboard'),
    path('accounts/', include('django.contrib.auth.urls')),

    # Connexions
    path('login/student/', views.StudentLoginView.as_view(), name='login_student'),
    path('login/professor/', views.ProfessorLoginView.as_view(), name='login_professor'),
    path('login/admin/', views.AdminLoginView.as_view(), name='login_admin'),

    # Étudiant
    path('notes/', views.notes_etudiant, name='notes_etudiant'),
    path('absences/', views.absences_etudiant, name='absences_etudiant'),
    path('emploi/', views.emploi_etudiant, name='emploi_etudiant'),
    path('discipline/', views.discipline_etudiant, name='discipline_etudiant'),
    path('messages/', views.messages_etudiant, name='messages_etudiant'),

    # Professeur
    path('professeur/ajouter_cours/', views.ajouter_cours, name='ajouter_cours'),
    path('professeur/ajouter_note/', views.ajouter_note, name='ajouter_note'),
    path('professeur/liste_etudiants/', views.liste_etudiants, name='liste_etudiants'),
    path('matieres/', views.liste_matieres, name='liste_matieres'),
    path('cours/matiere/<str:matiere>/', views.cours_etudiant, name='cours_etudiant'),
    

    # Cours


    # Déconnexion
    path('logout/', views.deconnexion, name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)