from django.db import models


class Invoice(models.Model):

    invoice_no = models.AutoField(primary_key=True)

    customer_name = models.CharField(max_length=200)

    gstin = models.CharField(max_length=100)

    address = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"INV-{self.invoice_no}"


class WorkDetail(models.Model):

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name='work_details'
    )

    challan_no = models.CharField(max_length=100)

    hsn_no = models.CharField(max_length=100)

    po_number = models.CharField(max_length=100)

    vehicle_no = models.CharField(max_length=100)

    place_supply = models.CharField(max_length=200)

    delivery_date = models.DateField()

    item_name = models.CharField(max_length=200)

    rate = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    qty = models.IntegerField()

    def __str__(self):
        return self.item_name