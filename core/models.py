from django.db import models
class Supplier(models.Model):
    name=models.CharField('Nome',max_length=120)
    email=models.EmailField(blank=True)
    def __str__(self): return self.name
class Product(models.Model):
    name=models.CharField('Produto',max_length=120)
    sku=models.CharField(max_length=30,unique=True)
    supplier=models.ForeignKey(Supplier,on_delete=models.PROTECT)
    stock=models.PositiveIntegerField('Estoque',default=0)
    minimum=models.PositiveIntegerField('Mínimo',default=10)
    daily_demand=models.PositiveIntegerField('Demanda diária estimada',default=1)
    @property
    def forecast(self): return self.daily_demand*7
    @property
    def reorder(self): return max(0,self.minimum+self.forecast-self.stock)
    def __str__(self): return self.name
class Delivery(models.Model):
    code=models.CharField(max_length=30,unique=True)
    destination=models.CharField(max_length=120)
    deadline=models.DateField()
    status=models.CharField(max_length=20,choices=[('pending','Pendente'),('transit','Em trânsito'),('done','Entregue')],default='pending')
    def __str__(self): return self.code
class Task(models.Model):
    product=models.OneToOneField(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField()
    done=models.BooleanField(default=False)
