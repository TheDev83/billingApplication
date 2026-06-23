from django.contrib import admin
from .models import Invoice, WorkDetail


class WorkDetailAdmin(admin.TabularInline):
    model = WorkDetail
    extra = 0


class InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        'invoice_no',
        'customer_name',
        'gstin',
        'created_at'
    )

    inlines = [WorkDetailAdmin]


admin.site.register(Invoice, InvoiceAdmin)