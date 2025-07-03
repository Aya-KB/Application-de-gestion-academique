from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/student/', views.StudentLoginView.as_view(), name='login_student'),
    path('login/professor/', views.ProfessorLoginView.as_view(), name='login_professor'),
    path('login/admin/', views.AdminLoginView.as_view(), name='login_admin'),
    path('logout/', views.deconnexion, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('matieres/', views.liste_matieres, name='liste_matieres'),  # <-- route pour la liste des matières
    path('cours/matiere/<str:matiere>/', views.cours_etudiant, name='cours_etudiant'),

]
