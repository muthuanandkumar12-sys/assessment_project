from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_form, name='student_form'),
    path('questions/', views.questions_page, name='questions_page'),
    path('submit/', views.submit_assessment, name='submit_assessment'),
    path('submissions/', views.admin_submissions, name='admin_submissions'),
    path('submissions/<int:submission_id>/', views.view_submission, name='view_submission'),
]
