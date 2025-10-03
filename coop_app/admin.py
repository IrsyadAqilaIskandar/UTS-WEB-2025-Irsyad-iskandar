from django.contrib import admin
from .models import Mahasiswa, Lowongan, PendaftaranMagang, LaporanKemajuan, LaporanAkhir, Certificate
from django.contrib import messages

@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('mahasiswa', 'nomor', 'tanggal_terbit', 'perusahaan', 'periode')
    search_fields = ('mahasiswa__user__username', 'mahasiswa__nim', 'nomor', 'perusahaan')
    list_filter = ('tanggal_terbit',)
    readonly_fields = ('created_at',)

@admin.register(LaporanAkhir)
class LaporanAkhirAdmin(admin.ModelAdmin):
    list_display = ('mahasiswa', 'tanggal')
    search_fields = ('mahasiswa__user__username','mahasiswa__nim')
    actions = ['create_certificate_from_laporan']

    def create_certificate_from_laporan(self, request, queryset):
        created = 0
        for lap in queryset:
            mhs = lap.mahasiswa
            p = PendaftaranMagang.objects.filter(mahasiswa=mhs).order_by('-applied_at').first()
            perusahaan = ''
            periode = ''
            if p:
                perusahaan = p.perusahaan or (p.lowongan.perusahaan if p.lowongan else '')
                periode = p.periode or ''
            cert = Certificate.objects.create(
                mahasiswa=mhs,
                perusahaan=perusahaan or '',
                periode=periode or '',
                mata_kuliah="Mata Kuliah Coop",
                konversi_nilai='', 
            )
            created += 1
        self.message_user(request, f"{created} sertifikat dibuat.", level=messages.SUCCESS)
    create_certificate_from_laporan.short_description = "Buat sertifikat dari LaporanAkhir yang dipilih"

admin.site.register(Mahasiswa)
admin.site.register(Lowongan)
admin.site.register(PendaftaranMagang)
admin.site.register(LaporanKemajuan)

