from rest_framework import serializers
from .models import SchoolClass, Subject, Section, Syllabus


class SyllabusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Syllabus
        fields = "__all__"


class SectionSerializer(serializers.ModelSerializer):
    syllabus = SyllabusSerializer(many=True, read_only=True)

    class Meta:
        model = Section
        fields = "__all__"


class SubjectSerializer(serializers.ModelSerializer):
    sections = SectionSerializer(many=True, read_only=True)

    class Meta:
        model = Subject
        fields = "__all__"


class SchoolClassSerializer(serializers.ModelSerializer):
    subjects = SubjectSerializer(many=True, read_only=True)

    class Meta:
        model = SchoolClass
        fields = "__all__"

    def validate(self, data):
        division = data.get("division")
        order = data.get("order")

        if order is None:
            raise serializers.ValidationError({"order": "Order is required."})

        if order < 1 or order > 10:
            raise serializers.ValidationError("Classes must be between 1 and 10.")

        if division == "LP" and not (1 <= order <= 4):
            raise serializers.ValidationError("LP School can only have classes 1–4.")

        if division == "HS" and not (5 <= order <= 10):
            raise serializers.ValidationError("High School can only have classes 5–10.")

        data["name"] = f"Class {order}"

        return data
