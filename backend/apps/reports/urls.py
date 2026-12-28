from django.urls import path

from .models import Report
from .views import (ManagerReportListView, ReportDecisionView,
                    ReportDetailView, ReportListCreateView)

urlpatterns = [
    path('', ReportListCreateView.as_view()),
    path('<int:pk>/', ReportDetailView.as_view()),
    path('manage/', ManagerReportListView.as_view()),
    path('manage/<int:pk>/validate/',
         ReportDecisionView.as_view(decision=Report.Status.VALIDATED)),
    path('manage/<int:pk>/reject/',
         ReportDecisionView.as_view(decision=Report.Status.REJECTED)),
]