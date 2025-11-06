from django.db import models
import uuid
from django.conf import settings
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    id = models.UUIDField(primary_key=True , default=uuid.uuid4 , editable=False)
    full_name = models.CharField(max_length=255 , blank=True , null = True)
    email = models.EmailField(unique=True)
    ROLE_CHOICES = (
    ('student' , 'Student'),
    ('supervisor', 'Supervisor'),
    ('admin', 'Admin'),
    )
    role = models.CharField(max_length=20 , choices=ROLE_CHOICES, default='student')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    username = None

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

class Project(models.Model):
    STATUS_CHOICES =(
        ('draft' , 'Draft'),
        ('pending', 'Pending Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    id = models.UUIDField(primary_key=True , default=uuid.uuid4 , editable=False)
    title = models.CharField(max_length=255)
    abstract = models.TextField(blank=True , null=True)
    description = models.TextField(blank=True , null=True)
    university = models.CharField(max_length=255 , blank=True , null=True)
    major = models.CharField(max_length=255, blank=True, null=True)
    year = models.PositiveSmallIntegerField(blank=True, null=True)
    students = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='projects', blank=True)
    supervisor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='supervised_projects')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    is_public = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('-created_at',)

    def __str__(self):
        return f"{self.title} ({self.year})" if self.year else self.title

class ProjectFile(models.Model):
    FILE_TYPE = (
        ('report' , 'Report'),
        ('presentation' , 'Presentation'),
        ('image' , 'Image'),
        ('video' , 'Video'),
        ('other' , 'Other')
    )

    id = models.UUIDField(primary_key=True , editable=False , default=uuid.uuid4)
    project = models.ForeignKey(Project , on_delete=models.CASCADE, related_name='files')
    file_type = models.CharField(max_length=20, choices=FILE_TYPE)
    file = models.URLField(max_length=1024)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.project.title} - {self.get_file_type_display()}"
    
class ProjectLink(models.Model):
    def __str__(self):
        return f"{self.project.title} - {self.get_link_type_display()}"
    LINK_TYPE = (
        ('github', 'GitHub'),
        ('drive', 'Google Drive'),
        ('demo', 'Demo'),
        ('other', 'Other'),
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='links')
    link_type = models.CharField(max_length=20, choices=LINK_TYPE)
    url = models.URLField(max_length=1024)

class ProjectComment(models.Model):
    def __str__(self):
        return f"{self.project.title} comment by {self.author.email if self.author else 'Unknown'}"
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)