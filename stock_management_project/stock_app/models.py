from django.db import models

# Create your models here.

class StockDb(models.Model):
    Product = models.CharField(max_length=100, blank=True, null=True)
    Quantity = models.IntegerField(blank=True, null=True)
    Cost_price = models.IntegerField(blank=True, null=True)
    Retail_price =  models.IntegerField(blank=True, null=True)
    Purchase_date = models.DateField(blank=True, null=True)
    Expiry_date = models.DateField(blank=True, null=True)

class SaleDb(models.Model):
    Customer = models.CharField(max_length=100, blank=True, null=True)
    Customer_number = models.IntegerField(blank=True, null=True)
    Product = models.CharField(max_length=100, blank=True, null=True)
    Quantity = models.IntegerField(blank=True, null=True)
    Amount = models.IntegerField(blank=True, null=True)
    Date = models.DateField(blank=True, null=True)