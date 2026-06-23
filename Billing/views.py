from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Invoice, WorkDetail


@login_required(login_url='/')
def Billing(request):

    # SAVE DATA
    if request.method == 'POST':

        # CUSTOMER DETAILS
        customer_name = request.POST.get('customer_name')

        gstin = request.POST.get('gstin')

        address = request.POST.get('address')

        # SAVE MAIN INVOICE
        invoice = Invoice.objects.create(

            customer_name=customer_name,

            gstin=gstin,

            address=address

        )

        # GET DYNAMIC FIELD DATA
        challan_no = request.POST.getlist('challan_no[]')

        hsn_no = request.POST.getlist('hsn_no[]')

        po_number = request.POST.getlist('po_number[]')

        vehicle_no = request.POST.getlist('vehicle_no[]')

        place_supply = request.POST.getlist('place_supply[]')

        delivery_date = request.POST.getlist('delivery_date[]')

        item_name = request.POST.getlist('item_name[]')

        rate = request.POST.getlist('rate[]')

        qty = request.POST.getlist('qty[]')

        # SAVE MULTIPLE WORK DETAILS
        for i in range(len(challan_no)):

            WorkDetail.objects.create(

                invoice=invoice,

                challan_no=challan_no[i],

                hsn_no=hsn_no[i],

                po_number=po_number[i],

                vehicle_no=vehicle_no[i],

                place_supply=place_supply[i],

                delivery_date=delivery_date[i],

                item_name=item_name[i],

                rate=rate[i],

                qty=qty[i]

            )

        # AFTER SUBMIT GO TO DASHBOARD
        return redirect('dashboard')

    # AUTO INVOICE NUMBER
    last_invoice = Invoice.objects.order_by(
        '-invoice_no'
    ).first()

    if last_invoice:

        next_invoice = last_invoice.invoice_no + 1

    else:

        next_invoice = 1

    context = {

        'next_invoice': next_invoice

    }

    return render(

        request,

        "NewBilling.html",

        context

    )