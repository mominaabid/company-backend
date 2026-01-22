from django.db import models
from cloudinary.models import CloudinaryField


# ---------------- Media Uploads ----------------
class MediaFile(models.Model):
    title = models.CharField(max_length=255)
    file = CloudinaryField('file', blank=True, null=True, resource_type='auto')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# ---------------- Home Hero ----------------
class HomeHero(models.Model):
    title = models.CharField(max_length=200)
    typewriter_phrases = models.TextField(
        help_text="Comma-separated value propositions"
    )
    subtitle = models.TextField()

    video = CloudinaryField(
        'video',
        blank=True,
        null=True,
        resource_type='video',
    )

    primary_button_text = models.CharField(max_length=100, default="Start a Project")
    secondary_button_text = models.CharField(max_length=100, default="View Services")

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return self.title


# ---------------- Home Stats ----------------
class HomeStat(models.Model):
    name = models.CharField(max_length=100)
    value = models.PositiveIntegerField(default=0)
    suffix = models.CharField(max_length=10, default="+")
    icon = models.CharField(
        max_length=50,
        choices=[
            ('Users', 'Clients'),
            ('Award', 'Achievements'),
            ('Workflow', 'Processes'),
            ('Shield', 'Reliability'),
        ],
        default='Users',
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.name} ({self.value}{self.suffix})"


# ---------------- Home Intro ----------------
class HomeIntro(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField()

    image = CloudinaryField(
        'image',
        blank=True,
        null=True,
        resource_type='image',
    )

    achievements = models.TextField(
        help_text="Comma-separated credibility statements"
    )

    primary_button_text = models.CharField(max_length=100, default="View Services")
    secondary_button_text = models.CharField(max_length=100, default="Contact Us")

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return self.title


# ---------------- Home Services ----------------
class HomeService(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    icon = models.CharField(
        max_length=50,
        choices=[
            ('Cpu', 'AI Systems'),
            ('Laptop', 'Web Applications'),
            ('Workflow', 'Automation'),
            ('Database', 'Backend Engineering'),
            ('Shield', 'Security & Performance'),
        ],
        default='Cpu',
    )

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


# ---------------- Home Process ----------------
class HomeProcess(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    icon = models.CharField(
        max_length=50,
        choices=[
            ('Search', 'Discovery'),
            ('Layers', 'Architecture'),
            ('Code2', 'Implementation'),
            ('TrendingUp', 'Optimization'),
        ],
        default='Search',
    )

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


# ---------------- Home Tools ----------------
class HomeTool(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    icon = models.CharField(
        max_length=50,
        choices=[
            ('Cpu', 'AI / ML'),
            ('Laptop', 'Frontend'),
            ('Database', 'Backend'),
            ('Cloud', 'Infrastructure'),
        ],
        default='Laptop',
    )

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


# ---------------- Home FAQ ----------------
class HomeFAQ(models.Model):
    question = models.CharField(max_length=200)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.question


# ---------------- Home CTA ----------------
class HomeCTA(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    button_text = models.CharField(max_length=100, default="Talk to Us")

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return self.title
