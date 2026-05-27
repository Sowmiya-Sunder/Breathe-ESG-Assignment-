from django.urls import path

from .views import (
    TotalEmissionView,
    CategoryEmissionView,
    PendingApprovalView
)

urlpatterns = [

    path(
        'total-emissions/',
        TotalEmissionView.as_view()
    ),

    path(
        'category-emissions/',
        CategoryEmissionView.as_view()
    ),

    path(
        'pending-records/',
        PendingApprovalView.as_view()
    ),
]