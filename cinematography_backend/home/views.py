# home/views.py

from rest_framework import viewsets, filters
from .models import HomeHero, HomeStat, HomeIntro, HomeService, HomeProcess, HomeTool, HomeFAQ, HomeCTA
from .serializers import HomeHeroSerializer, HomeStatSerializer, HomeIntroSerializer, HomeServiceSerializer, HomeProcessSerializer, HomeToolSerializer, HomeFAQSerializer, HomeCTASerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from .models import MediaFile
from rest_framework.pagination import PageNumberPagination

class HomeHeroViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeHero.objects.filter(is_active=True)
    serializer_class = HomeHeroSerializer
    ordering = ['created_at']

class HomeStatViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeStat.objects.filter(is_active=True)
    serializer_class = HomeStatSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['order', 'name']
    ordering = ['order']

class HomeIntroViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeIntro.objects.filter(is_active=True)
    serializer_class = HomeIntroSerializer
    ordering = ['created_at']

class NoPagination(PageNumberPagination):
    page_size = None

class HomeServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeService.objects.filter(is_active=True)
    serializer_class = HomeServiceSerializer
    pagination_class = NoPagination
    ordering = ['order']


class HomeProcessViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeProcess.objects.filter(is_active=True)
    serializer_class = HomeProcessSerializer
    pagination_class = NoPagination
    ordering = ['order']


class HomeToolViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeTool.objects.filter(is_active=True)
    serializer_class = HomeToolSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['order', 'title']
    ordering = ['order']

class HomeFAQViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeFAQ.objects.filter(is_active=True)
    serializer_class = HomeFAQSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['order', 'question']
    ordering = ['order']

class HomeCTAViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HomeCTA.objects.filter(is_active=True)
    serializer_class = HomeCTASerializer
    ordering = ['created_at']

class UploadMediaView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        file_serializer = MediaFileSerializer(data=request.data)
        if file_serializer.is_valid():
            file_serializer.save()
            return Response(file_serializer.data, status=201)
        else:
            return Response(file_serializer.errors, status=400)