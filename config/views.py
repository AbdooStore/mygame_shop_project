from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt 
from django.contrib.auth.decorators import login_required 
import json
import uuid 
# تأكد من استيراد النماذج (Models) المطلوبة
from .models import UserProfile, Order 
# قد تحتاج لإزالة الاستيرادات الخاصة بالإيميل مثل django.conf.settings و send_mail

# ----------------------------------------------------
# 1. دالة جلب بيانات المستخدم (API: /api/user/data/)
# ----------------------------------------------------
def get_user_data(request):
    """
    جلب بيانات المستخدم (الاسم والنقاط) للمستخدم الحالي الذي سجل دخوله.
    """
    if not request.user.is_authenticated:
        return JsonResponse({'isAuthenticated': False})

    user = request.user
    
    # الحصول على ملف Profile (نقاط المستخدم)
    try:
        profile = user.userprofile
    except UserProfile.DoesNotExist:
        profile, created = UserProfile.objects.get_or_create(user=user)

    user_data = {
        'isAuthenticated': True,
        'id': user.id,
        'name': user.get_full_name() or user.username,
        'points': profile.points, 
        'googleId': None, # يمكن جلبها إذا لزم الأمر
    }
    
    # (تم حذف منطق جلب Google ID للاختصار)

    return JsonResponse(user_data)


# ----------------------------------------------------
# 2. دالة إنشاء الطلب (تم حذف منطق إرسال الإيميل)
# ----------------------------------------------------
def create_order(request):
    if request.method == 'POST' and request.user.is_authenticated:
        try:
            # 1. استخراج بيانات الطلب
            game_name = request.POST.get('game_name')
            package_amount = request.POST.get('package_amount')
            
            # 2. إنشاء رقم طلب فريد
            order_number = str(uuid.uuid4()).split('-')[0].upper()

            # 3. حفظ الطلب في قاعدة البيانات
            Order.objects.create(
                user=request.user,
                order_number=order_number,
                game_name=game_name,
                package_amount=package_amount,
                status='Pending'
            )
            
            # (تم حذف جميع الأوامر الخاصة بإرسال الإيميل)

            return JsonResponse({'success': True, 'order_number': order_number})
        
        except Exception as e:
            # التعامل مع أي خطأ قد يحدث أثناء إنشاء الطلب
            return JsonResponse({'success': False, 'message': f'Order creation failed: {str(e)}'}, status=500)
    
    return JsonResponse({'success': False, 'message': 'Authentication required or invalid method.'}, status=400)

from django.shortcuts import render

def services1(request):
    return render(request, "Our Services1.html")

def services2(request):
    return render(request, "Our Services2.html")

def support1(request):
    return render(request, "Support1.html")

def company1(request):
    return render(request, "The company1.html")
