from collections import defaultdict
from datetime import timedelta
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from Billing.models import WorkDetail

@login_required(login_url='/')
def receive_page(request):

    last_month = timezone.now() - timedelta(days=30)

    works = WorkDetail.objects.filter(
        invoice__created_at__gte=last_month
    ).select_related('invoice').order_by('invoice__customer_name')

    grouped_data = defaultdict(list)

    for work in works:

        company = work.invoice.customer_name

        grouped_data[company].append(work)

    context = {

        'grouped_data': dict(grouped_data)

    }

    return render(request, 'receive/receive.html', context)