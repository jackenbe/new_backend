from rest_framework.status import HTTP_201_CREATED

from .models import Report
from .serializers import ReportSerializer, RegisterSerializer, ReportGetSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
import requests
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
import requests

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer



@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def report_create(request):
    if request.method == "POST":
        serializer = ReportSerializer(data=request.data)
        if serializer.is_valid():
            image = serializer.validated_data['media']
            if not image:
                return Response({"error": "No image uploaded"}, status=400)


            api_url = "https://strikenet-ai-api.onrender.com/api/classify"
            files = {
                "file": (image.name, image.read(), image.content_type)
            }
            response = requests.post(api_url, files=files)
            print(response.json())
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def report_get(request):
    reports = Report.objects.all()
    serializer = ReportGetSerializer(reports, many=True)
    return Response(serializer.data)