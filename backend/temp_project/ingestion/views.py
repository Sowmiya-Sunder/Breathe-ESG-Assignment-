import pandas as pd

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser

from records.models import (
    Organization,
    DataSource,
    EmissionRecord
)

from normalization.utils import normalize_unit


class CSVUploadView(APIView):

    parser_classes = [MultiPartParser, FormParser]

    # TEST API
    def get(self, request):

        return Response({
            "message": "Upload API working successfully"
        })

    # CSV UPLOAD API
    def post(self, request):

        file = request.FILES.get('file')

        if not file:
            return Response(
                {"error": "No file uploaded"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:

            # READ CSV
            df = pd.read_csv(file)

            # GET ORGANIZATION
            organization = Organization.objects.first()

            if not organization:
                return Response(
                    {"error": "No organization found"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # CREATE DATA SOURCE
            data_source = DataSource.objects.create(
                organization=organization,
                source_type='CSV',
                uploaded_by=(
                    request.user
                    if request.user.is_authenticated
                    else None
                ),
                original_file_name=file.name
            )

            created_records = []

            # PROCESS EACH ROW
            for _, row in df.iterrows():

                # NORMALIZE UNIT
                normalized_unit = normalize_unit(
                    str(row['unit']).lower()
                )

                # EMISSION CALCULATION
                emission_factor = 0.82

                emission_value = (
                    float(row['quantity']) * emission_factor
                )

                # VALIDATION STATUS
                status_value = 'PENDING'

                if float(row['quantity']) <= 0:
                    status_value = 'FLAGGED'

                # CREATE RECORD
                record = EmissionRecord.objects.create(
                    organization=organization,

                    data_source=data_source,

                    category=row['category'],

                    description=row['description'],

                    quantity=row['quantity'],

                    unit=row['unit'],

                    normalized_unit=normalized_unit,

                    emission_value=emission_value,

                    status=status_value,

                    record_date='2025-05-01'
                )

                created_records.append({
                    "record_id": record.id,
                    "category": record.category,
                    "emission_value": emission_value,
                    "status": status_value
                })

            return Response({
                "message": "CSV uploaded successfully",
                "total_records": len(created_records),
                "records": created_records
            })

        except Exception as e:

            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )