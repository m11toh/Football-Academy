from django.db import models
from django.contrib.auth.models import User
from datetime import date


class Category(models.Model):
    CATEGORIES_CHOICES = [
        ('U9', 'Under 10'),
        ('U11', 'Under 12'),
        ('U13', 'Under 14'),
        ('U15', 'Under 16'),
        ('U17', 'Under 18'),
    ]

    name = models.CharField(max_length=20, choices=CATEGORIES_CHOICES, unique=True)
    coach = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL,
        null=True, 
        blank=True, 
        related_name='categories'
        )


    def __str__(self):
        return self.name


class Player(models.Model):

    user = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True,
        blank=True,
        related_name='players'
        )
        
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    position = models.CharField(max_length=50)
    category = models.ForeignKey(
        'Category', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='players'
        )
    parent_name = models.CharField(max_length=100)
    parent_contact = models.CharField(max_length=20)



    @property
    def age(self):
        # Calculate age based on date_of_birth
        if self.date_of_birth:
            today = date.today()
            age = today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
            return age
        return None

    def save (self, *args, **kwargs):
        # Automatically assign the player to the coach of the category if not already assigned
        if self.category and self.category.coach:
            self.user = self.category.coach
        super().save(*args, **kwargs)


    def __str__(self):
        return self.name

# Create your models here.
