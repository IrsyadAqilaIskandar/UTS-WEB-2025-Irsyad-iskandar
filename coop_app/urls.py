from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('jobs/', views.jobs, name='jobs'),
    path('jobs/apply/<int:job_id>/', views.job_apply, name='job_apply'),
    path('confirm/', views.confirm_internship, name='confirm'),
    path('progress/', views.progress, name='progress'),
    path('final/', views.final_report, name='final'),
    path('certificate/', views.certificate, name='certificate'),
]
