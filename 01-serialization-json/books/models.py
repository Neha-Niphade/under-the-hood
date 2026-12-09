from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)

    def __str__(self):
        return self.title
    
"""- models.Model → tells Django this class represents a database table.
- CharField → stores text.
- max_length → maximum number of characters."""