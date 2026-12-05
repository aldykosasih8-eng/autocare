from celery import shared_task
from django.utils import timezone

@shared_task
def kirim_pengingat_servis(kendaraan_nama, jenis_servis):
    waktu = timezone.now().strftime("%Y-%m-%d %H:%M:%S")
    pesan = f"[{waktu}] PENGINGAT SERVIS: Kendaraan '{kendaraan_nama}' waktunya melakukan '{jenis_servis}'!"
    print(pesan)
    return pesan