from django.db import models

class SchoolClass(models.Model):
    DIVISION_CHOICES = [
        ("LP", "LP School (Class 1–4)"),
        ("HS", "High School (Class 5–10)"),
    ]
    division = models.CharField(max_length=2, choices=DIVISION_CHOICES, default="LP")
    name = models.CharField(max_length=50,unique=True)
    order = models.IntegerField(default=1,unique=True)
    image = models.ImageField(upload_to="class_images/", blank=True, null=True)

    def __str__(self):
        return f"{self.get_division_display()} - {self.name}"


class Subject(models.Model):
    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE, related_name="subjects")
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="subject_images/", blank=True, null=True)

    def __str__(self):
        return f"{self.school_class.name} - {self.name}"


class Section(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="sections")
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True, null=True)
    order = models.IntegerField(default=1)
    image = models.ImageField(upload_to="section_images/", blank=True, null=True)

    def __str__(self):
        return f"{self.subject.name} - {self.title}"


class Syllabus(models.Model):  # Chapters
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name="syllabus")
    chapter_title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    order = models.IntegerField(default=1)
    image = models.ImageField(upload_to="syllubus_images/", blank=True, null=True)


    def __str__(self):
        return f"{self.section.title} - {self.chapter_title}"
