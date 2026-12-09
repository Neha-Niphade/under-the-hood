from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book-list'),
    path('add/', views.add_book, name='add-book'),
    path('delete/<int:book_id>/', views.delete_book, name='delete-book'),
    path('update/<int:book_id>/', views.update_book, name='update-book'),
]
#URL routing directs incoming requests to the appropriate view.

'''delete/<int:book_id>/
- delete/ → fixed URL text.
- <int:book_id> → dynamic parameter.
- int → tells Django to expect an integer.
- book_id → name of the variable that will receive that integer.'''