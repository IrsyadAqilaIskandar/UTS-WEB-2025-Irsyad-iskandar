from django import forms
from django.contrib.auth.models import User
from .models import Mahasiswa, PendaftaranMagang, LaporanKemajuan, LaporanAkhir

class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, required=True)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['nim','program_studi','angkatan','jenis_kelamin','email_outlook','whatsapp','cv','portofolio','bukti_konsultasi','sptjm']

class KonfirmasiMagangForm(forms.ModelForm):
    class Meta:
        model = PendaftaranMagang
        fields = [
            'periode', 'lowongan', 'perusahaan', 'posisi', 'alamat_perusahaan', 'bidang_usaha', 'supervisor', 'supervisor_email', 'supervisor_wa',
            'surat_konfirmasi'
        ]

class LaporanKemajuanForm(forms.ModelForm):
    class Meta:
        model = LaporanKemajuan
        fields = ['bulan','profil_perusahaan','jobdesk','lingkungan','pembelajaran','gap']

class LaporanAkhirForm(forms.ModelForm):
    class Meta:
        model = LaporanAkhir
        fields = ['ringkasan','evaluasi_supervisor','file']
