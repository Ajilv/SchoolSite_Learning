from rest_framework import viewsets
from .models import SchoolClass, Subject, Section, Syllabus
from .serializers import (
    SchoolClassSerializer,
    SubjectSerializer,
    SectionSerializer,
    SyllabusSerializer,
)
from .permissions import IsAdminOrReadOnly


class SchoolClassViewSet(viewsets.ModelViewSet):
    serializer_class = SchoolClassSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        queryset = SchoolClass.objects.all()
        division = self.request.query_params.get("division")
        if division:  # filter by LP/HS
            queryset = queryset.filter(division=division)
        return queryset


class SubjectViewSet(viewsets.ModelViewSet):
    serializer_class = SubjectSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        queryset = Subject.objects.all()
        class_id = self.request.query_params.get("class_id")
        if class_id:
            queryset = queryset.filter(school_class_id=class_id)
        return queryset


class SectionViewSet(viewsets.ModelViewSet):
    serializer_class = SectionSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        queryset = Section.objects.all()
        subject_id = self.request.query_params.get("subject_id")
        if subject_id:
            queryset = queryset.filter(subject_id=subject_id)
        return queryset


class SyllabusViewSet(viewsets.ModelViewSet):
    serializer_class = SyllabusSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        queryset = Syllabus.objects.all()
        section_id = self.request.query_params.get("section_id")
        if section_id:
            queryset = queryset.filter(section_id=section_id)
        return queryset
