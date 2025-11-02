from django.conf import settings
from django.db import models

class Province(models.Model):
    name = models.CharField(max_length=100, unique=True)
    class Meta:
        ordering = ["name"]
    def __str__(self): return self.name

class Municipality(models.Model):
    name = models.CharField(max_length=150)
    province = models.ForeignKey(Province, on_delete=models.CASCADE, related_name="municipalities")
    class Meta:
        unique_together = ("name", "province")
        ordering = ["province__name", "name"]
    def __str__(self): return f"{self.name} ({self.province})"

class Ward(models.Model):
    number = models.PositiveIntegerField()
    municipality = models.ForeignKey(Municipality, on_delete=models.CASCADE, related_name="wards")
    class Meta:
        unique_together = ("number", "municipality")
        ordering = ["municipality__name", "number"]
    def __str__(self): return f"Ward {self.number} - {self.municipality}"

class CommunityMember(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    ward = models.ForeignKey(Ward, null=True, blank=True, on_delete=models.SET_NULL)
    def __str__(self): return self.user.get_username()

class Complaint(models.Model):
    CATEGORY = [
        ("water", "Water"),
        ("electricity", "Electricity"),
        ("housing", "Housing"),
        ("crime", "Crime"),
        ("other", "Other"),
    ]
    STATUS = [
        ("received", "Received"),
        ("in_progress", "In Progress"),
        ("resolved", "Resolved"),
    ]
    member = models.ForeignKey(CommunityMember, on_delete=models.CASCADE, related_name="complaints")
    title = models.CharField(max_length=160)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY)
    status = models.CharField(max_length=20, choices=STATUS, default="received")
    ward = models.ForeignKey(Ward, on_delete=models.PROTECT, related_name="complaints")
    photo = models.ImageField(upload_to="complaint_photos/", null=True, blank=True)
    upvotes = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name="upvoted_complaints")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self): return f"{self.title} [{self.get_status_display()}]"
