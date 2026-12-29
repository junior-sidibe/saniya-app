from django.urls import path
from .views import (CollectionListCreateView, InterventionActionView,
                    MissionListView)

urlpatterns = [
    path('', CollectionListCreateView.as_view()),
    path('missions/', MissionListView.as_view()),
] + [
    path(f'interventions/<int:pk>/{name}/',
         InterventionActionView.as_view(action=name))
    for name in ('start', 'finish', 'validate', 'refuse')
]