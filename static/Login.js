// في ملف Login.js (الكود الكامل والمصحح بترتيب الأحداث النهائي)

// ----------------------------------------------------
// 1. الدوال الأساسية لجلب وتحديث واجهة المستخدم
// ----------------------------------------------------

function updateUIForUser(user) {
    const loginLink = document.getElementById('loginLink');
    const menuToggle = document.getElementById('menuToggle');
    const pointsDisplayHeader = document.getElementById('pointsDisplayHeader');

    const userNameDisplay = document.getElementById('userNameDisplay');
    const userPointsDisplay = document.getElementById('userPointsDisplay');
    const headerPointsValue = document.getElementById('headerPointsValue');

    if (user && user.isAuthenticated) {
        if (loginLink) loginLink.style.display = 'none';
        if (menuToggle) menuToggle.style.display = 'block';
        if (pointsDisplayHeader) pointsDisplayHeader.style.display = 'block';

        if (userNameDisplay) userNameDisplay.textContent = user.name;
        if (userPointsDisplay) userPointsDisplay.textContent = user.points;
        if (headerPointsValue) headerPointsValue.textContent = user.points;

        localStorage.setItem('currentUser', JSON.stringify(user));

    } else {
        if (loginLink) loginLink.style.display = 'block';
        if (menuToggle) menuToggle.style.display = 'none';
        if (pointsDisplayHeader) pointsDisplayHeader.style.display = 'none';

        localStorage.removeItem('currentUser');
    }
}

function getCurrentUser() {
    const user = localStorage.getItem('currentUser');
    return user ? JSON.parse(user) : null;
}

async function fetchUserDataAndInitialize() {
    try {
        const response = await fetch('/api/user/data/');

        if (response.ok) {
            const userData = await response.json();
            updateUIForUser(userData);
            return userData;
        }

    } catch (error) {
        console.error('فشل جلب بيانات المستخدم:', error);
    }

    updateUIForUser(null);
    return null;
}

// ----------------------------------------------------
// 2. دالة إضافة النقاط (processPayment)
// ----------------------------------------------------

// (ضع دالة processPayment هنا)

// ----------------------------------------------------
// 3. التهيئة (Initialization) - الترتيب النهائي المصحح
// ----------------------------------------------------

document.addEventListener('DOMContentLoaded', () => {
    // 1. تشغيل وظيفة المصادقة
    fetchUserDataAndInitialize();

    // 2. تعريف العناصر
    const menuToggle = document.getElementById('menuToggle');
    const sidebar = document.getElementById('sidebar');

    // =========================================================
    // 🚨 الخطوة 1: منع انتشار الحدث داخل القائمة (لحل مشكلة التعليق)
    // =========================================================
    if (sidebar) {
        sidebar.addEventListener('mousedown', (event) => { // نستخدم mousedown هنا
            event.stopPropagation();
        });
    }

    // 3. ربط زر الهمبرجر (للفتح والإغلاق بالزر نفسه)
    if (menuToggle && sidebar) {
        menuToggle.addEventListener('click', () => {
            sidebar.classList.toggle('open');
        });
    }

    // 4. ربط الإغلاق عند النقر خارج القائمة (باستخدام mousedown)
    if (sidebar) {
        document.addEventListener('mousedown', (event) => { // 🚨 نستخدم mousedown هنا

            // نتحقق من عدم النقر على زر الهمبرجر
            const isClickInsideToggle = menuToggle ? menuToggle.contains(event.target) : false;

            if (sidebar.classList.contains('open') && !isClickInsideToggle) {
                sidebar.classList.remove('open');
            }
        });

    };
    // 🚨 ربط زر تسجيل الخروج 🚨
    const logoutButton = document.getElementById('logoutLink');
    if (logoutButton) {
        logoutButton.addEventListener('click', (e) => {
            e.preventDefault(); // منع الرابط من الانتقال قبل تنفيذ الدالة
            handleLogout();

        });
    }

});
// 5. (أوامر تهيئة أخرى)


/**
 * دالة لمعالجة تسجيل الخروج.
 * تمسح بيانات المستخدم وتعيد توجيهه إلى صفحة تسجيل الخروج الخاصة بـ Django.
 */
function handleLogout() {
    // 1. تنظيف بيانات المستخدم المخزنة محليًا
    localStorage.removeItem('currentUser');

    // 2. تحديث الواجهة لإخفاء عناصر المستخدم المسجل وإظهار زر الدخول
    updateUIForUser(null);

    // 3. إعادة توجيه المستخدم إلى مسار تسجيل الخروج الخاص بـ Django
    // نفترض أن مسار تسجيل الخروج لديك هو '/accounts/logout/' أو '/logout/'
    window.location.href = '/accounts/logout/';
    // ملاحظة: تأكد من أن هذا المسار صحيح في ملف urls.py الخاص بـ Django
}