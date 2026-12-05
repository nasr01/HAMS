from django.db import models


class Specialty(models.Model):
    """
    Medical specialty model representing different medical fields.
    Each doctor belongs to one specialty.
    """
    
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text="Name of the medical specialty"
    )
    
    description = models.TextField(
        blank=True,
        help_text="Description of the specialty"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'specialties'
        verbose_name = 'Specialty'
        verbose_name_plural = 'Specialties'
        ordering = ['name']
    
    def __str__(self):
        return self.name
