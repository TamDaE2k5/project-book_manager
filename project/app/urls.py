from django.urls import path
from . import views
# from app.views import page_404

urlpatterns = [
    path('', views.main, name='trang chu'),
    path('nhom1/', views.gioi_thieu, name='gioi thieu'),
    path('tu_sach/', views.tu_sach, name='thong tin sach'),
    path('tu_sach/search/', views.tim_sach, name='tim sach'),
    path('tu_sach/add/', views.them_sach, name='them sach'),
    path('tu_sach/details/<int:id>', views.book_infor, name='details'),

    path('tac_gia/', views.all_tac_gia, name='thong tin tac gia'),
    path('tac_gia/details/<int:id>', views.tac_gia_infor, name='details tac_gia'),

    path('nxb/', views.all_nxb, name='cac nha xuat ban'),
    path('nxb/details/<int:id>', views.nxb_infor, name='nha xuat ban'),
]
