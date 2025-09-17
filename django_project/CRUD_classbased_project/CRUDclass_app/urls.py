from django.urls import path

from . import views

urlpatterns = [
    path('', views.BookListView.as_view(),name='booklist'),
    path('createview/', views.BookCreateView.as_view(),name='createbook'),
    path('detailview/<int:pk>/', views.BookDetailView.as_view(),name='details'),
    path('updateview/<int:pk>/', views.BookUpdateView.as_view(),name='update'),
    path('deleteview/<int:pk>/', views.BookDeleteView.as_view(),name='delete'),
]
