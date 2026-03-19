from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q, Avg
from django.core.paginator import Paginator
from .models import Computer
from .forms import ComputerForm

def computer_list(request):
    search_query = request.GET.get('search', '')
    brand_filter = request.GET.get('brand', '')
    
    computers = Computer.objects.all()
    
    if search_query:
        computers = computers.filter(
            Q(name__icontains=search_query) |
            Q(brand__icontains=search_query) |
            Q(processor__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    if brand_filter:
        computers = computers.filter(brand=brand_filter)
    
    computers = computers.order_by('-created_at')
    
    # Pagination
    paginator = Paginator(computers, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Statistics
    total_computers = computers.count()
    avg_price = computers.aggregate(avg_price=Avg('price'))['avg_price'] or 0
    
    context = {
        'page_obj': page_obj,
        'total_computers': total_computers,
        'avg_price': avg_price,
        'search_query': search_query,
        'brand_filter': brand_filter,
        'brands': Computer.BRAND_CHOICES,
    }
    return render(request, 'computers/computer_list.html', context)

def computer_detail(request, pk):
    computer = get_object_or_404(Computer, pk=pk)
    return render(request, 'computers/computer_detail.html', {'computer': computer})

def computer_create(request):
    if request.method == 'POST':
        form = ComputerForm(request.POST)
        if form.is_valid():
            computer = form.save()
            messages.success(request, f'"{computer.name}" kompyuteri muvaffaqiyatli qo\'shildi!')
            return redirect('computer_detail', pk=computer.pk)
    else:
        form = ComputerForm()
    
    return render(request, 'computers/computer_form.html', {
        'form': form,
        'title': 'Yangi Kompyuter Qo\'shish',
        'button_text': 'Qo\'shish'
    })

def computer_update(request, pk):
    computer = get_object_or_404(Computer, pk=pk)
    
    if request.method == 'POST':
        form = ComputerForm(request.POST, instance=computer)
        if form.is_valid():
            computer = form.save()
            messages.success(request, f'"{computer.name}" kompyuteri muvaffaqiyatli yangilandi!')
            return redirect('computer_detail', pk=computer.pk)
    else:
        form = ComputerForm(instance=computer)
    
    return render(request, 'computers/computer_form.html', {
        'form': form,
        'computer': computer,
        'title': 'Kompyuterni Tahrirlash',
        'button_text': 'Yangilash'
    })

def computer_delete(request, pk):
    computer = get_object_or_404(Computer, pk=pk)
    
    if request.method == 'POST':
        computer_name = computer.name
        computer.delete()
        messages.success(request, f'"{computer_name}" kompyuteri muvaffaqiyatli o\'chirildi!')
        return redirect('computer_list')
    
    return render(request, 'computers/computer_confirm_delete.html', {'computer': computer})
