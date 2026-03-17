from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

WOREDA_CHOICES = [
    ('zone', 'Zone Wide'),
    ('weradijo', 'Weradijo Woreda'),
    ('atotiulo', 'Atotiulo Woreda'),
    ('halaba_kulito', 'Halaba Kulito Ketema'),
    ('wera', 'Wera Woreda'),
]

CATEGORY_CHOICES = [
    ('election', 'ምርጫ'),
    ('party', 'ፓርቲ'),
    ('administration', 'አስተዳደር'),
    ('peace_security', 'ሰላም እና ጸጥታ'),
    ('economy', 'ኢኮኖሚ'),
    ('communication', 'ኮሚኒኬሽን'),
    ('education', 'ትምህርት'),
    ('health', 'ጤና'),
    ('stadium', 'ስታዲየም'),
    ('agriculture', 'ግብርና'),
]

class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='news/', blank=True, null=True)
    woreda = models.CharField(max_length=20, choices=WOREDA_CHOICES)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title