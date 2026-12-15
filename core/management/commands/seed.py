from django.core.management.base import BaseCommand
from core.models import Product,Supplier,Delivery
from django.utils import timezone
from datetime import timedelta
class Command(BaseCommand):
    def handle(self,*args,**kwargs):
        s,_=Supplier.objects.get_or_create(name='Atlas Distribuição')
        for i,(name,stock,demand) in enumerate([('Sensor industrial',8,4),('Cabo de rede',240,12),('Roteador',42,3),('Monitor',5,2),('Switch',78,5),('Coletor de dados',16,3)]):
            Product.objects.get_or_create(sku=f'NX-{100+i}',defaults=dict(name=name,stock=stock,daily_demand=demand,supplier=s))
        for i,city in enumerate(['Brasília','Goiânia','São Paulo']): Delivery.objects.get_or_create(code=f'NX-D{i+1}',defaults=dict(destination=city,deadline=timezone.localdate()+timedelta(days=i),status=['transit','pending','done'][i]))
        self.stdout.write(self.style.SUCCESS('Dados demonstrativos cadastrados.'))
