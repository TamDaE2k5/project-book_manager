from django import forms
from .models import Sach, TacGia, Nxb, ThongTin

class SachForm(forms.ModelForm):
    class Meta:
        model = Sach
        fields = ['ten_sach']

class TacGiaForm(forms.ModelForm):
    class Meta:
        model = TacGia
        fields = ['ten_tac_gia']

class NxbForm(forms.ModelForm):
    class Meta:
        model = Nxb
        fields = ['ten_nxb']

class ThongTinForm(forms.ModelForm):
    class Meta:
        model = ThongTin
        fields = ['the_loai', 'nam_xuat_ban', 'danh_gia', 'trang_tiep_tuc', 'nguon_goc', 'vi_tri_sach']
