# في ملف config/models.py (الكود المصحح)

from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import models
from django.contrib.auth.models import User # لاستخدام نموذج المستخدم الافتراضي

# 🚨 نموذج UserProfile (لا تغيير هنا)
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    points = models.IntegerField(default=0)
    google_id = models.CharField(max_length=255, blank=True, null=True, unique=True)

    def __str__(self):
        return self.user.username
    
# 🔑 دالة Signal: تم تبسيطها والاعتماد على created=True فقط
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    # نستخدم created=True لنتأكد أنه يتم تشغيلها عند الإنشاء فقط
    if created:
        UserProfile.objects.create(user=instance)

# نموذج الطلب (Order Model)
class Order(models.Model):
    # حقل لربط الطلب بالمستخدم الذي قام بتسجيل الدخول
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    # تفاصيل الطلب (يمكنك تعديل هذه الحقول لاحقًا)
    order_number = models.CharField(max_length=50, unique=True)
    game_name = models.CharField(max_length=100)
    package_amount = models.CharField(max_length=100)
    
    # حالة الطلب
    STATUS_CHOICES = [
        ('Pending', 'قيد الانتظار'),
        ('Accepted', 'تم القبول'),
        ('Rejected', 'مرفوض'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    
    # الوقت
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Order #{self.order_number} by {self.user.username}"

# ملاحظة: يجب أن يكون لديك نموذج (Model) للمستخدم (User) إما جاهزًا أو تستخدم النموذج الافتراضي في Django