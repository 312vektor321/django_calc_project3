from django.db import models

# Create your models here.
class CalculationHistory(models.Model):
    operation_str = models.CharField(max_length=255) 
    
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Запись истории"
        verbose_name_plural = "История вычислений"
        ordering = ['-timestamp'] 

    def __str__(self):
        return f"[{self.timestamp.strftime('%Y-%m-%d %H:%M')}] {self.operation_str}"