from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Mahasiswa(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nim = models.CharField(max_length=20, unique=True)
    program_studi = models.CharField(max_length=100)
    angkatan = models.IntegerField()
    jenis_kelamin = models.CharField(max_length=10, blank=True)
    email_outlook = models.EmailField(blank=True)
    whatsapp = models.CharField(max_length=20, blank=True)
    cv = models.FileField(upload_to="cv/", blank=True, null=True)
    portofolio = models.FileField(upload_to="portofolio/", blank=True, null=True)
    bukti_konsultasi = models.FileField(upload_to="bukti_konsultasi/", blank=True, null=True)
    sptjm = models.FileField(upload_to="sptjm/", blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} ({self.nim})"
    
    class Meta:
        verbose_name = "Mahasiswa"
        verbose_name_plural = "Mahasiswa"

class Lowongan(models.Model):
    perusahaan = models.CharField(max_length=100)
    posisi = models.CharField(max_length=100)
    periode = models.CharField(max_length=50, blank=True)
    deskripsi = models.TextField(blank=True)

    def __str__(self):
        return f"{self.posisi} - {self.perusahaan}"
    
    class Meta:
        verbose_name = "Lowongan"
        verbose_name_plural = "Lowongan"

class PendaftaranMagang(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Menunggu konfirmasi'),
        ('accepted', 'Diterima'),
        ('rejected', 'Ditolak'),
    ]

    mahasiswa = models.ForeignKey(Mahasiswa, on_delete=models.CASCADE)
    lowongan = models.ForeignKey(Lowongan, on_delete=models.SET_NULL, null=True, blank=True)

    perusahaan = models.CharField(max_length=200, blank=True)
    posisi = models.CharField(max_length=200, blank=True)
    periode = models.CharField(max_length=100, blank=True, null=True)
    alamat_perusahaan = models.TextField(blank=True)
    bidang_usaha = models.CharField(max_length=200, blank=True)

    supervisor = models.CharField(max_length=100, blank=True)
    supervisor_email = models.EmailField(blank=True)
    supervisor_wa = models.CharField(max_length=20, blank=True)

    surat_konfirmasi = models.FileField(upload_to="konfirmasi/", blank=True, null=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.mahasiswa} - {self.posisi or self.perusahaan or 'Belum ditentukan'} ({self.get_status_display()})"

    class Meta:
        verbose_name = "Pendaftaran Magang"
        verbose_name_plural = "Pendaftaran Magang"



class LaporanKemajuan(models.Model):
    mahasiswa = models.ForeignKey(Mahasiswa, on_delete=models.CASCADE)
    bulan = models.CharField(max_length=50)
    profil_perusahaan = models.TextField(blank=True)
    jobdesk = models.TextField(blank=True)
    lingkungan = models.TextField(blank=True)
    pembelajaran = models.TextField(blank=True)
    gap = models.TextField(blank=True)
    tanggal = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.mahasiswa} - {self.bulan}"
    
    class Meta:
        verbose_name = "Laporan Kemajuan"
        verbose_name_plural = "Laporan Kemajuan"

class LaporanAkhir(models.Model):
    mahasiswa = models.ForeignKey(Mahasiswa, on_delete=models.CASCADE)
    ringkasan = models.TextField()
    evaluasi_supervisor = models.TextField(blank=True)
    file = models.FileField(upload_to="laporan_akhir/", blank=True, null=True)
    tanggal = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Laporan Akhir {self.mahasiswa}"
    
    class Meta:
        verbose_name = "Laporan Akhir"
        verbose_name_plural = "Laporan Akhir"

class Certificate(models.Model):
    mahasiswa = models.ForeignKey(Mahasiswa, on_delete=models.CASCADE)
    nomor = models.CharField("Nomor Sertifikat", max_length=100, blank=True)
    tanggal_terbit = models.DateField("Tanggal Terbit", default=timezone.now)

    perusahaan = models.CharField("Nama Perusahaan", max_length=255, blank=True)
    periode = models.CharField("Periode Magang", max_length=100, blank=True)
    mata_kuliah = models.CharField("Mata Kuliah", max_length=100, default="Mata Kuliah Coop")
    konversi_nilai = models.CharField("Konversi Nilai", max_length=100, blank=True,
                                      help_text="a=4.0 atau 80 dst.")

    file = models.FileField(upload_to="sertifikat/", blank=True, null=True)
    catatan = models.TextField("Catatan", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Sertifikat"
        verbose_name_plural = "Sertifikat"

    def __str__(self):
        return f"Cert: {self.mahasiswa.user.username} - {self.nomor or self.tanggal_terbit}"


