from django.urls import path
from . import views

urlpatterns = [
    path('', views.trip_create, name='trip-create'),
    path('trips/', views.trip_list, name='trip-list'),
    path('trips/<int:pk>/', views.trip_detail, name='trip-detail'),
    path('trips/<int:pk>/delete/', views.trip_delete, name='trip-delete'),
    path('trips/<int:pk>/add-item/', views.add_itinerary_item, name='add-itinerary-item'),
    path('trips/<int:pk>/add-budget/', views.add_budget_item, name='add-budget-item'),
    path('item/<int:pk>/delete/', views.delete_itinerary_item, name='delete-itinerary-item'),
    path('budget/<int:pk>/delete/', views.delete_budget_item, name='delete-budget-item'),
]
