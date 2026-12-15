import csv
from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required,user_passes_test
from django.views.decorators.http import require_POST
from django.http import HttpResponse
from django.db.models import F,Sum
from .models import Product,Delivery,Task
@login_required
def home(request):
    products=Product.objects.all()
    return render(request,'home.html',{'products':products,'total':products.count(),'units':products.aggregate(n=Sum('stock'))['n'] or 0,'critical':products.filter(stock__lte=F('minimum')).count(),'deliveries':Delivery.objects.all(),'tasks':Task.objects.filter(done=False),'active':Delivery.objects.exclude(status='done').count()})
@user_passes_test(lambda u:u.is_staff)
@require_POST
def automate(request):
    for p in Product.objects.all():
        if p.reorder: Task.objects.update_or_create(product=p,defaults={'quantity':p.reorder,'done':False})
        else: Task.objects.filter(product=p).update(done=True)
    return redirect('/')
@login_required
def report(request):
    response=HttpResponse(content_type='text/csv'); response['Content-Disposition']='attachment; filename=estoque.csv'
    writer=csv.writer(response); writer.writerow(['SKU','Produto','Estoque','Previsao 7 dias','Reposicao'])
    for p in Product.objects.all(): writer.writerow([p.sku,p.name,p.stock,p.forecast,p.reorder])
    return response
