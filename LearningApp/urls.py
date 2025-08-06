from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SchoolClassViewSet,
    SubjectViewSet,
    SectionViewSet,
    SyllabusViewSet,
)

router = DefaultRouter()
router.register(r'classes', SchoolClassViewSet, basename='classes')
router.register(r'subjects', SubjectViewSet, basename='subjects')
router.register(r'sections', SectionViewSet, basename='sections')
router.register(r'syllabus', SyllabusViewSet, basename='syllabus')


urlpatterns = [
    path('', include(router.urls)),
]
