from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from .models import TrafficFine


# Dashboard and Search
def index(request):

    search = request.GET.get('search', '')

    fines = TrafficFine.objects.all().order_by('-id')

    if search:
        fines = fines.filter(
            vehicle_number__icontains=search
        )

    total_fines = TrafficFine.objects.count()

    paid_fines = TrafficFine.objects.filter(
        status='Paid'
    ).count()

    pending_fines = TrafficFine.objects.filter(
        status='Pending'
    ).count()

    total_amount = TrafficFine.objects.aggregate(
        total=Sum('fine_amount')
    )['total'] or 0

    context = {
        'fines': fines,
        'search': search,
        'total_fines': total_fines,
        'paid_fines': paid_fines,
        'pending_fines': pending_fines,
        'total_amount': total_amount,
    }

    return render(request, 'index.html', context)


# CREATE
def add_fine(request):

    if request.method == 'POST':

        TrafficFine.objects.create(
            owner_name=request.POST.get('owner_name'),
            vehicle_number=request.POST.get('vehicle_number'),
            violation=request.POST.get('violation'),
            fine_amount=request.POST.get('fine_amount'),
            status=request.POST.get('status')
        )

        return redirect('index')

    return render(request, 'add_fine.html')


# UPDATE
def edit_fine(request, id):

    fine = get_object_or_404(TrafficFine, id=id)

    if request.method == 'POST':

        fine.owner_name = request.POST.get('owner_name')
        fine.vehicle_number = request.POST.get('vehicle_number')
        fine.violation = request.POST.get('violation')
        fine.fine_amount = request.POST.get('fine_amount')
        fine.status = request.POST.get('status')

        fine.save()

        return redirect('index')

    return render(
        request,
        'edit_fine.html',
        {'fine': fine}
    )


# DELETE
def delete_fine(request, id):

    if request.method == 'POST':

        fine = get_object_or_404(TrafficFine, id=id)
        fine.delete()

    return redirect('index')
