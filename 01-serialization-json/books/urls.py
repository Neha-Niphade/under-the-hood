from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book-list'),
    path('add/', views.add_book, name='add-book'),
]
#URL routing directs incoming requests to the appropriate view.