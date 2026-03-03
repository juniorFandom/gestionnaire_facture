from django.db import models
from django.contrib.auth.models import User

class Customer(models.Model):
    #model pour les clients
    sex_type=(
        ('M','masculin'),
        ('F','feminin'),
    )
    name = models.CharField(max_length=12)
    phone = models.BigIntegerField()
    addresse = models.CharField(max_length=1000)
    sex = models.CharField(max_length=1, choices =sex_type)
    zip_code = models.CharField(max_length=6)
    age = models.IntegerField()
    save_by = models.ForeignKey(User, on_delete=models.PROTECT)


    class meta:
        verbose_name = 'customer'
        verbose_name_plural = 'customers'
    
    def __str__(self):
        return f"{self.name}"

    

class Invoice(models.Model):
    # models des factures 
    invoices_type = (
        ('R','recu'),
        ('P','Proforma'),
        ('F','Facture'),
    )


    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)

    add_invoices_date = models.DateField(auto_now=True)

    save_by = models.ForeignKey(User, on_delete=models.PROTECT)

    last_update_date = models.DateField(null=True, blank=True)

    total = models.DecimalField(max_digits=1200, decimal_places=2)

    paid = models.BooleanField(default=True)

    type = models.CharField(max_length=1, choices=invoices_type)

    comment = models.TextField(max_length=100, blank=True, null = True)

    class meta:
        verbose_name = 'invoice'
        verbose_name_plural = 'inoices'
    
    def __str__(self):
        return f"{self.customer.name}======{self.total}============{self.paid}"
    




class Article(models.Model):
    # models pour les articles
    invoices = models.ForeignKey(Invoice, on_delete=models.CASCADE)

    name = models.CharField(max_length=23)

    price = models.DecimalField(max_digits=23, decimal_places=2)

    description = models.TextField(max_length=23, blank=True, null= True)

    total =models.DecimalField(max_digits=23, decimal_places=2)

    quantite = models.IntegerField()

    class meta:
        verbose_name = 'article'
        verbose_name_plural = 'articles'


    def __str__(self):
        return f"{self.name}___{self.price}____{self.quantite}"
    

    @property
    def get_total(self):
        return  self.price*self.quantite


    
