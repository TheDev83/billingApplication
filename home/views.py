from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# IMPORT MODELS
from Billing.models import WorkDetail


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            return render(request, 'login.html', {

                'error': 'Invalid Username or Password'

            })

    return render(request, 'login.html')


@login_required(login_url='/')
def dashboard(request):

    # FETCH ALL WORK DATA
    works = WorkDetail.objects.all().order_by('-id')

    # TOTAL COUNT
    total_works = works.count()

    context = {

        'works': works,

        'total_works': total_works

    }

    return render(

        request,

        'dashboard.html',

        context

    )


def logout_view(request):

    logout(request)

    return redirect('login')