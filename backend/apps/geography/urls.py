from django.urls import path

from .views import CommuneListView, QuartierListView

urlpatterns = [
    path('communes/', CommuneListView.as_view()),
    path('quartiers/', QuartierListView.as_view()),
]