from django.db import models


class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ("Starters", "Starters"),
        ("Mains", "Mains"),
        ("Breads & Rice", "Breads & Rice"),
        ("Desserts & Drinks", "Desserts & Drinks"),
    ]

    name = models.CharField(max_length=120)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES)
    price_inr = models.PositiveIntegerField()
    description = models.TextField()
    is_veg = models.BooleanField(default=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.name} (INR {self.price_inr})"


class StaffMember(models.Model):
    name = models.CharField(max_length=120)
    designation = models.CharField(max_length=120)
    bio = models.TextField()
    photo_filename = models.CharField(max_length=120)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.name} - {self.designation}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.email})"
