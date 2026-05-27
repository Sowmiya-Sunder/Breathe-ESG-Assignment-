from rest_framework.views import APIView
from rest_framework.response import Response

from django.db.models import Sum

from .models import EmissionRecord


class TotalEmissionView(APIView):

    def get(self, request):

        total = EmissionRecord.objects.aggregate(
            total_emissions=Sum('emission_value')
        )

        return Response(total)


class CategoryEmissionView(APIView):

    def get(self, request):

        data = (
            EmissionRecord.objects
            .values('category')
            .annotate(
                total_emissions=Sum('emission_value')
            )
        )

        return Response(data)


class PendingApprovalView(APIView):

    def get(self, request):

        pending_records = (
            EmissionRecord.objects
            .filter(status='PENDING')
            .values(
                'id',
                'category',
                'quantity',
                'emission_value',
                'status'
            )
        )

        return Response(pending_records)