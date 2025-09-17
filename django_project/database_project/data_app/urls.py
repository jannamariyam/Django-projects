from django .urls import path

from data_app import views

urlpatterns = [
path("", views.Table_show)
]