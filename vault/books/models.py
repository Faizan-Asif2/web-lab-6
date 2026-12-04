from django.db import models
from django.conf import settings
from django.urls import reverse


class Book(models.Model):

    GENRES = [
        ('Tech', 'Tech'),
        ('Fiction', 'Fiction'),
        ('History', 'History'),
    ]

    title = models.CharField(max_length=120)
    author = models.CharField(max_length=80)
    genre = models.CharField(max_length=10, choices=GENRES)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    is_available = models.BooleanField(default=True)

    added_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )

    class Meta:
        ordering = ['-rating', 'title']

    def get_absolute_url(self):
        return reverse('books:book_detail', args=[self.pk])

    def __str__(self):
        return self.title