from django.db import models

# Create your models here.

class TacGia(models.Model):
    id_tac_gia = models.AutoField(primary_key=True, db_column='id_tac_gia')
    ten_tac_gia = models.CharField(max_length=255)

    class Meta:
        managed = True
        db_table = 'tac_gia'

    def __str__(self):
        return self.ten_tac_gia


class Nxb(models.Model):
    id_nxb = models.AutoField(primary_key=True, db_column='id_nxb')
    ten_nxb = models.CharField(max_length=255)
    vi_tri_nxb = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'nxb'

    def __str__(self):
        return self.ten_nxb


class Sach(models.Model):
    id_sach = models.AutoField(primary_key=True, db_column='id_sach')
    ten_sach = models.CharField(max_length=255)
    ma_tac_gia = models.ForeignKey(TacGia, models.CASCADE, db_column='Ma_tac_gia', related_name='BOOK')
    ma_nxb = models.ForeignKey(Nxb, models.CASCADE, db_column='Ma_nxb', related_name='BOOK')

    class Meta:
        managed = True
        db_table = 'sach'

    def __str__(self):
        return self.ten_sach


class ThongTin(models.Model):
    ma_sach = models.OneToOneField(Sach, models.CASCADE, db_column='Ma_sach', primary_key=True, related_name='INFOR')
    vi_tri_sach = models.CharField(max_length=255, blank=True, null=True)
    nguon_goc = models.CharField(max_length=255, blank=True, null=True)
    nam_xuat_ban = models.IntegerField(blank=True, null=True)  # Year không có riêng, nên dùng int
    danh_gia = models.IntegerField(blank=True, null=True)
    the_loai = models.CharField(max_length=255)
    trang_tiep_tuc = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'thong_tin'
