from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator

class Calculation(models.Model):
    input1 = models.DecimalField(max_digits=20, decimal_places=10)
    input2 = models.DecimalField(max_digits=20, decimal_places=10)
    operation = models.CharField(max_length=1, validators=[MinLengthValidator(1)])
    result = models.DecimalField(max_digits=20, decimal_places=10, blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='calculations')

    def __str__(self):
        return f"{self.input1} {self.operation} {self.input2} = {self.result}"