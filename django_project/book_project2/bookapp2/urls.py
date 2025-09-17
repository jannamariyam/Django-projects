from django.urls import path

from .import views
urlpatterns = [
path("create-book", views.createBook,name='createBook'),
path("author/",views.create_Author,name="author"),
path("",views.listBook,name='listbook'),
path("detailsview/<int:book_id>/",views.detailsView,name="details"),
path("updateview/<int:book_id>/",views.updateBook,name="update"),
path("deleteview/<int:book_id>/",views.deleteView,name="delete"),
path("list-authors/", views.list_authors, name="list_authors"),
path("delete-author/<int:author_id>/", views.delete_author_by_id, name="delete_author"),
path("update-author/<int:author_id>/", views.update_author_by_id, name="update_author"),
path('search/', views.search, name='search'),
path('index/',views.index),




]
