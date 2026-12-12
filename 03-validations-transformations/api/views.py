
from .serializers import (
    RegistrationSerializer,
    PaginationSerializer,
    SkillsSerializer
)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class RegistrationView(APIView):

    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)

        if serializer.is_valid():
            return Response(
                {"message": "Validation successful!"},
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class PaginationView(APIView):

    def get(self, request):
        serializer = PaginationSerializer(data=request.query_params)

        if serializer.is_valid():
            return Response({
                "message": "Valid pagination parameters",
                "data": serializer.validated_data
            })

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class SkillsView(APIView):

    def post(self, request):
        serializer = SkillsSerializer(data=request.data)

        if serializer.is_valid():
            return Response({
                "message": "Skills validated successfully!",
                "data": serializer.validated_data
            })

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
