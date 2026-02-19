from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import connection
from django.db.utils import OperationalError


class HealthCheckView(APIView):
    """
    General health check endpoint.
    Returns basic service status.
    """

    authentication_classes = []
    permission_classes = []

    def get(self, request):
        return Response(
            {"status": "healthy", "service": "django-server", "version": "1.0.0"},
            status=status.HTTP_200_OK,
        )


class DBHealthCheckView(APIView):
    """
    Database health check endpoint.
    Verifies connection to PostgreSQL database.
    """

    authentication_classes = []
    permission_classes = []

    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()

            return Response(
                {
                    "status": "healthy",
                    "database": "connected",
                    "service": "django-server",
                },
                status=status.HTTP_200_OK,
            )

        except OperationalError as e:
            return Response(
                {
                    "status": "unhealthy",
                    "database": "disconnected",
                    "error": str(e),
                    "service": "django-server",
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        except Exception as e:
            return Response(
                {
                    "status": "error",
                    "database": "unknown",
                    "error": str(e),
                    "service": "django-server",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
