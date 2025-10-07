from decimal import Decimal

from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.db import models


class NetworkNode(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=200)
    house_number = models.CharField(max_length=20)

    supplier = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='clients'
    )

    debt = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))]
    )

    hierarchy_level = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    products = models.ManyToManyField('Product', related_name='network_nodes',
                                      blank=True)
    employees = models.ManyToManyField(User, related_name='network_nodes',
                                       blank=True)


    class Meta:
        db_table = 'network_nodes'
        verbose_name = 'Network Node'
        verbose_name_plural = 'Network Nodes'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['city']),
            models.Index(fields=['country']),
            models.Index(fields=['hierarchy_level']),
        ]


    def __str__(self):
        return f"{self.name} (Level {self.hierarchy_level})"


    def save(self, *args, **kwargs):
        if self.supplier:
            self.hierarchy_level = self.supplier.hierarchy_level + 1
        else:
            self.hierarchy_level = 0
        super().save(*args, **kwargs)