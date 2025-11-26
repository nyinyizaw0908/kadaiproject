from django.db import models

CATEGORY_CHOICES = [
    ('N1', 'N1'),
    ('N2', 'N2'),
    ('N3', 'N3'),
    ('N4', 'N4'),
    ('N5', 'N5'),
]

class MessagePost(models.Model):
    category = models.CharField(max_length=2, choices=CATEGORY_CHOICES, blank=True, null=True)
    title = models.CharField(max_length=50, blank=True, null=True)
    message = models.TextField()
    name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    subject = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title or self.subject} - {self.message[:20]}..."
