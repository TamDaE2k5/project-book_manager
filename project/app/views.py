from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.template import loader
from .models import Sach, TacGia, ThongTin, Nxb
from .forms import SachForm, TacGiaForm, ThongTinForm, NxbForm

def gioi_thieu(request):
    tmp = loader.get_template('nhom_1.html')
    return HttpResponse(tmp.render())

def main(request):
    tmp =loader.get_template('index.html')
    return HttpResponse(tmp.render())

def tu_sach(request):
    # tmp = loader.get_template('all_book_info.html')
    # my_book = Sach.objects.all()
    my_book = Sach.objects.select_related('INFOR').all()
    context = {
        'my_book' : my_book,
        # 'book' : book
        # ben trai dung cho html, ben phai la lay cua DB
    }
    # return HttpResponse(tmp.render(context, request))
    return render(request, 'all_book_info.html', context)

def all_tac_gia(request):
    tmp = loader.get_template('all_tac_gia.html')
    tac_gia = TacGia.objects.all()
    context = {
        'tac_gia' : tac_gia
    }
    return HttpResponse(tmp.render(context, request))

def all_nxb(request):
    tmp = loader.get_template('all_nxb.html')
    nxb = Nxb.objects.all()
    context = {
        'nxb' : nxb
    }
    return HttpResponse(tmp.render(context, request))   

def nxb_infor(request, id):
    tmp = loader.get_template('nxb_infor.html')
    nxb = get_object_or_404(Nxb, id_nxb = id)
    nxb_phat_hanh = nxb.BOOK.all()
    context = {
        'nxb' : nxb,
        'nxb_phat_hanh' : nxb_phat_hanh
    }
    return HttpResponse(tmp.render(context,request))

def tac_gia_infor(request, id):
    tac_gia = get_object_or_404(TacGia, id_tac_gia = id)
    tac_gia_viet = tac_gia.BOOK.all()
    tmp = loader.get_template('tac_gia_infor.html')
    context = {
        'tac_gia' : tac_gia,
        'tac_gia_viet' : tac_gia_viet
    }
    return HttpResponse(tmp.render(context, request))
    
def book_infor(request, id):
    template = loader.get_template('book_infor.html')
    sach = get_object_or_404(Sach, id_sach=id)
    thong_tin = getattr(sach, 'INFOR', None)
    tac_gia = sach.ma_tac_gia
    nxb = sach.ma_nxb

    sach_form = SachForm(instance=sach)
    tacgia_form = TacGiaForm(instance=tac_gia)
    nxb_form = NxbForm(instance=nxb)
    thongtin_form = ThongTinForm(instance=thong_tin)

    if request.method == 'POST':
        print('vao method pót')
        action = request.POST.get('action')
        if action == 'delete':
            print('method xoa')
            if thong_tin:
                thong_tin.delete()
            sach.delete()
            if tac_gia.BOOK.count() == 0:
                tac_gia.delete()
            if nxb.BOOK.count() == 0:
                nxb.delete()
            return redirect('thong tin sach')
        elif action == 'update':
            print('vao update edit sach')
            sach_form = SachForm(request.POST, instance=sach)
            tacgia_form = TacGiaForm(request.POST, instance=tac_gia)
            nxb_form = NxbForm(request.POST, instance=nxb)
            thongtin_form = ThongTinForm(request.POST, instance=thong_tin)

            print("Sách:", sach_form.errors)
            print("Tác giả:", tacgia_form.errors)
            print("NXB:", nxb_form.errors)
            print("Thông tin:", thongtin_form.errors)
            if all([
                sach_form.is_valid(),
                tacgia_form.is_valid(),
                nxb_form.is_valid(),
                thongtin_form.is_valid()
            ]):
                print('edit sach')
                sach_form.save()
                tacgia_form.save()
                nxb_form.save()
                if thongtin_form.is_valid():
                    thongtin = thongtin_form.save(commit=False)
                    thongtin.ma_sach = sach
                    thongtin.save()
                else:
                    print(thongtin_form.errors)  # Kiểm tra lỗi trong console

                return redirect('details', id=sach.id_sach)
    # context = {
    #     'my_book': sach,
    #     'thong_tin': thong_tin,
    #     'tac_gia': tac_gia,
    #     'nxb': nxb,
    #     'sach_form': sach_form,
    #     'tacgia_form': tacgia_form,
    #     'nxb_form': nxb_form,
    #     'thongtin_form': thongtin_form,
    # }
    return render(request, 'book_infor.html', {
    'my_book': sach,
    'thong_tin': thong_tin,
    'sach_form': sach_form,
    'tacgia_form': tacgia_form,
    'nxb_form': nxb_form,
    'thongtin_form': thongtin_form,
})

def tim_sach(request):
    query = request.GET.get('q', '')
    ket_qua = []

    if query:
        ket_qua = Sach.objects.filter(ten_sach__icontains=query) 
        # | Sach.objects.filter(ma_tac_gia__ten_tac_gia__icontains=query) | Sach.objects.filter(ma_nxb__ten_nxb__icontains=query)

    return render(request, 'search_book.html', {'query': query,'ket_qua': ket_qua})


def them_sach(request):
    tmp = loader.get_template('add_book.html')
    if request.method == "POST":
        ten_sach = request.POST.get("ten_sach")
        ten_tac_gia = request.POST.get("ten_tac_gia")
        ten_nxb = request.POST.get("ten_nxb")
        vi_tri_nxb = request.POST.get("vi_tri_nxb")
        # tim || tao tac gia
        tac_gia, _ = TacGia.objects.get_or_create(ten_tac_gia=ten_tac_gia)
        # tim || tao nxb
        nxb, _ = Nxb.objects.get_or_create(
            ten_nxb=ten_nxb,
            defaults={'vi_tri_nxb': vi_tri_nxb}
        )

        sach = Sach.objects.create(
            ten_sach=ten_sach,
            ma_tac_gia=tac_gia,
            ma_nxb=nxb
        )
        
        # them thông tin rỗng về sách
        ThongTin.objects.create(
            ma_sach = sach,
            vi_tri_sach = '',
            nguon_goc = '',
            nam_xuat_ban = 0,
            danh_gia = 0,
            the_loai = '',
            trang_tiep_tuc = 0, 
        )
        return redirect("thong tin sach")
    return render(request, "add_book.html")

def page_404(request, exception):
    print('loi 404')
    return render(request, 'page_404.html', status=404)