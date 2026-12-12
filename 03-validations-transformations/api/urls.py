from django.urls import path
from .views import RegistrationView,PaginationView,SkillsView

urlpatterns = [
    path('register/', RegistrationView.as_view()),
    path('items/', PaginationView.as_view()),
    path('skills/', SkillsView.as_view()),
]