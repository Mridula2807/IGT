from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_form, name='student_form'),
     path('view/', views.student_view, name='student_view'),
]