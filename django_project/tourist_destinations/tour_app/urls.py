from django.urls import path
from .views import *
from .import views

urlpatterns=[
    path('create/',DestinationCreate.as_view(),name='destination_create'),
    path('detail/<int:pk>/',DestinationDetail.as_view(),name='destination_detail'),
    path('update/<int:pk>/',DestinationUpdate.as_view(),name='destination_update'),
    path('delete/<int:pk>/',DestinationDelete.as_view(),name='destination_delete'),
    path('search/<str:query>/',DestinationSearchViewSet.as_view(),name='destination_search'),

    path('create-destination/',views.create_destination,name='create_destination'),
    path('destination-fetch/<int:id>/',views.destination_fetch,name='destination_fetch'),
    path('update_detail/<int:id>/',views.update_detail,name='update_detail'),
    path('destination_delete/<int:id>/',views.destination_delete,name='destination_delete'),
    path('',views.index,name='index'),



]

