from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=25)
    model = models.CharField(max_length=100)
    release_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "products"
        verbose_name = "Product"
        verbose_name_plural = "Products"
        ordering = ["-release_date"]

    def __str__(self):
        return f"{self.name} - {self.model}"
