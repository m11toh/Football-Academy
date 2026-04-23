from django.urls import path
from .views import PlayerListCreateView, PlayerRetrieveUpdateDestroyView, CategoryListCreateView


urlpatterns = [    
    path('players/', PlayerListCreateView.as_view(), name='player-list'),
    path('players/<int:pk>/', PlayerRetrieveUpdateDestroyView.as_view(), name='player-detail'),
    path('categories/', CategoryListCreateView.as_view(), name='category-list'),
]