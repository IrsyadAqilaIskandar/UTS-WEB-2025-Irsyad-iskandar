from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, MahasiswaForm, KonfirmasiMagangForm, LaporanKemajuanForm, LaporanAkhirForm
from .models import Mahasiswa, Lowongan, PendaftaranMagang, LaporanKemajuan, LaporanAkhir, Certificate
from django.contrib import messages
from django.db import transaction

def dashboard(request):
    return render(request, 'coop_app/dashboard.html')

def register(request):
    if request.method == 'POST':
        uform = UserRegisterForm(request.POST)
        mform = MahasiswaForm(request.POST, request.FILES)
        if uform.is_valid() and mform.is_valid():
            try:
                with transaction.atomic():
                    user = uform.save(commit=False)
                    user.set_password(uform.cleaned_data['password'])
                    user.save()

                    mhs = mform.save(commit=False)
                    mhs.user = user
                    mhs.save()
                login(request, user)
                messages.success(request, "Pendaftaran berhasil dan profil lengkap.")
                return redirect('dashboard')
            except Exception as e:
                messages.error(request, f"Error dsaat menyimpan: {e}")
        else:
            messages.error(request, "Formulir belom lengkap atau terjadi error, periksa kembali.")
    else:
        uform = UserRegisterForm()
        mform = MahasiswaForm()
    return render(request, 'coop_app/register.html', {'uform': uform, 'mform': mform})

def login_view(request):
    msg = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            msg = 'Login gagal. Periksa username/password.'
    return render(request, 'coop_app/login.html', {'msg': msg})

def logout_view(request):
    logout(request)
    return redirect('dashboard')

@login_required(login_url='/login/')
def jobs(request):
    if request.user.is_staff:  
        jobs = Lowongan.objects.all().order_by('id')
        return render(request, 'coop_app/jobs.html', {
            'staff_view': True,
            'jobs': jobs
        })
    else:  
        jobs = Lowongan.objects.all().order_by('id')
        return render(request, 'coop_app/jobs.html', {
            'staff_view': False,
            'jobs': jobs
        })


@login_required(login_url='/login/')
def job_apply(request, job_id):
    job = get_object_or_404(Lowongan, id=job_id)
    mhs = get_object_or_404(Mahasiswa, user=request.user)
    exists = PendaftaranMagang.objects.filter(mahasiswa=mhs, lowongan=job).exists()
    if not exists:
        PendaftaranMagang.objects.create(mahasiswa=mhs, lowongan=job, periode=job.periode)
        messages.success(request, 'Anda berhasil mendaftar ke lowongan.')
    else:
        messages.info(request, 'Anda sudah mendaftar di lowongan ini.')
    return redirect('jobs')

@login_required(login_url='/login/')
def confirm_internship(request):
    mhs = getattr(request.user, 'mahasiswa', None)

    if mhs is None and request.user.is_staff:
        magangs = PendaftaranMagang.objects.select_related('mahasiswa', 'lowongan').order_by('-applied_at')
        return render(request, 'coop_app/confirm.html', {'staff_view': True, 'magangs': magangs})

    magang = PendaftaranMagang.objects.filter(mahasiswa=mhs).first()
    if request.method == 'POST':
        form = KonfirmasiMagangForm(request.POST, request.FILES, instance=magang)
        if form.is_valid():
            konfirmasi = form.save(commit=False)
            konfirmasi.mahasiswa = mhs
            konfirmasi.status = "pending" 
            konfirmasi.save()
            messages.success(request, 'Permintaan konfirmasi magang berhasil diajukan. Menunggu persetujuan admin.')
            return redirect('confirm') 
        else:
            messages.error(request, 'Form tidak valid. Periksa input Anda.')
    else:
        form = KonfirmasiMagangForm(instance=magang)

    return render(request, 'coop_app/confirm.html', {'form': form, 'magang': magang, 'staff_view': False})

@login_required(login_url='/login/')
def progress(request):
    mhs = getattr(request.user, 'mahasiswa', None)

    if mhs is None and request.user.is_staff:
        laporan = LaporanKemajuan.objects.select_related('mahasiswa').order_by('-tanggal')
        return render(request, 'coop_app/progress.html', {'staff_view': True, 'laporan': laporan})

    if request.method == 'POST':
        form = LaporanKemajuanForm(request.POST)
        if form.is_valid():
            lap = form.save(commit=False)
            lap.mahasiswa = mhs
            lap.save()
            messages.success(request, 'Laporan kemajuan tersimpan.')
            return redirect('progress')
    else:
        form = LaporanKemajuanForm()
    laporan = LaporanKemajuan.objects.filter(mahasiswa=mhs).order_by('-tanggal')
    return render(request, 'coop_app/progress.html', {'form': form, 'laporan': laporan, 'staff_view': False})


@login_required(login_url='/login/')
def final_report(request):
    mhs = getattr(request.user, 'mahasiswa', None)

    if mhs is None and request.user.is_staff:
        laporan = LaporanAkhir.objects.select_related('mahasiswa').order_by('-tanggal')
        return render(request, 'coop_app/final.html', {'staff_view': True, 'laporan': laporan})

    if request.method == 'POST':
        form = LaporanAkhirForm(request.POST, request.FILES)
        if form.is_valid():
            lap = form.save(commit=False)
            lap.mahasiswa = mhs
            lap.save()
            messages.success(request, 'Laporan akhir tersimpan.')
            return redirect('final')
    else:
        form = LaporanAkhirForm()
    laporan = LaporanAkhir.objects.filter(mahasiswa=mhs).order_by('-tanggal')
    return render(request, 'coop_app/final.html', {'form': form, 'laporan': laporan, 'staff_view': False})

@login_required(login_url='/login/')
def certificate(request):
    mhs = getattr(request.user, 'mahasiswa', None)
    if mhs is None and request.user.is_staff:
        certs = Certificate.objects.select_related('mahasiswa').order_by('-tanggal_terbit')
        return render(request, 'coop_app/certificate.html', {'staff_view': True, 'certs': certs})
    cert = Certificate.objects.filter(mahasiswa=mhs).order_by('-tanggal_terbit').first()
    final = LaporanAkhir.objects.filter(mahasiswa=mhs).first()
    return render(request, 'coop_app/certificate.html', {'final': final, 'mhs': mhs, 'cert': cert, 'staff_view': False})
