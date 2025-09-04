from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import TacGia, Nxb, Sach, ThongTin

admin.site.register(TacGia)
admin.site.register(Nxb)
admin.site.register(Sach)
admin.site.register(ThongTin)
