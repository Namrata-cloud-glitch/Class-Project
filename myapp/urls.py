from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Student URLs
    path('students/', views.student_list, name='student_list'),
    path('add-student/', views.add_student, name='add_student'),
    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),

    # Result URLs
    path('results/', views.result_list, name='result_list'),
    path('add-result/', views.add_result, name='add_result'),
]