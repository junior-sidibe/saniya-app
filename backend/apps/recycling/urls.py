from django.urls import path
from .views import ReceptionListCreateView

urlpatterns = [path('receptions/', ReceptionListCreateView.as_view())]