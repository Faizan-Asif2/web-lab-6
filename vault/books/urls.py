from django.urls import path
from .views import BookListView, BookDetailView
from .views import BookCreateView

app_name = 'books'

urlpatterns = [
    path('', BookListView.as_view(), name='book_list'),
    path('<int:pk>/', BookDetailView.as_view(), name='book_detail'),
    path('add/', BookCreateView.as_view(), name='book_add'),
]