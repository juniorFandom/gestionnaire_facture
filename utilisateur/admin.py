from django.contrib import admin
from .models import *

class AdminCustomer(admin.ModelAdmin):
    list_display = ['name','phone','addresse','sex','zip_code','age','save_by']


class AdminInvoices(admin.ModelAdmin):
    list_display = ['customer','add_invoices_date','save_by', 'last_update_date','total','paid','type','comment']

admin.site.register(Customer,AdminCustomer)
admin.site.register(Invoice,AdminInvoices)
admin.site.register(Article)