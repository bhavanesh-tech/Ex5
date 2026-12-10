from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []

    operations = [
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("message", models.TextField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="MenuItem",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                (
                    "category",
                    models.CharField(
                        choices=[
                            ("Starters", "Starters"),
                            ("Mains", "Mains"),
                            ("Breads & Rice", "Breads & Rice"),
                            ("Desserts & Drinks", "Desserts & Drinks"),
                        ],
                        max_length=40,
                    ),
                ),
                ("price_inr", models.PositiveIntegerField()),
                ("description", models.TextField()),
                ("is_veg", models.BooleanField(default=True)),
            ],
            options={"ordering": ["id"]},
        ),
        migrations.CreateModel(
            name="StaffMember",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("designation", models.CharField(max_length=120)),
                ("bio", models.TextField()),
                ("photo_filename", models.CharField(max_length=120)),
            ],
            options={"ordering": ["id"]},
        ),
    ]
