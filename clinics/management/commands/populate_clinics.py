# clinics/management/commands/populate_clinics.py
from django.core.management.base import BaseCommand
from clinics.models import Clinic


class Command(BaseCommand):
    help = 'Populate database with sample clinics in Istanbul with real coordinates'

    def handle(self, *args, **kwargs):
        # Clear existing clinics
        Clinic.objects.all().delete()

        clinics_data = [
            # Beşiktaş
            {
                'name': 'Beşiktaş Veteriner Kliniği',
                'clinic_type': 'vet',
                'address': 'Levent Caddesi No:45, 34330 Beşiktaş',
                'phone': '0212 123 45 67',
                'il': 'İstanbul',
                'ilce': 'Beşiktaş',
                'mahalle': 'Levent',
                'latitude': 41.081620,
                'longitude': 29.010610
            },
            {
                'name': 'Etiler Pet Shop',
                'clinic_type': 'petshop',
                'address': 'Nispetiye Caddesi No:12, 34337 Etiler',
                'phone': '0212 234 56 78',
                'il': 'İstanbul',
                'ilce': 'Beşiktaş',
                'mahalle': 'Etiler',
                'latitude': 41.079820,
                'longitude': 29.022840
            },
            {
                'name': 'Ortaköy Veteriner & Pet',
                'clinic_type': 'both',
                'address': 'Ortaköy İskele Meydanı No:8, 34347 Ortaköy',
                'phone': '0212 345 67 89',
                'il': 'İstanbul',
                'ilce': 'Beşiktaş',
                'mahalle': 'Ortaköy',
                'latitude': 41.055320,
                'longitude': 29.026960
            },

            # Kadıköy
            {
                'name': 'Moda Veteriner Kliniği',
                'clinic_type': 'vet',
                'address': 'Moda Caddesi No:67, 34710 Kadıköy',
                'phone': '0216 456 78 90',
                'il': 'İstanbul',
                'ilce': 'Kadıköy',
                'mahalle': 'Moda',
                'latitude': 40.984440,
                'longitude': 29.025280
            },
            {
                'name': 'Fenerbahçe Pet Center',
                'clinic_type': 'petshop',
                'address': 'Bağdat Caddesi No:234, 34726 Fenerbahçe',
                'phone': '0216 567 89 01',
                'il': 'İstanbul',
                'ilce': 'Kadıköy',
                'mahalle': 'Fenerbahçe',
                'latitude': 40.969820,
                'longitude': 29.045600
            },
            {
                'name': 'Bostancı Veteriner Hastanesi',
                'clinic_type': 'vet',
                'address': 'Bağdat Caddesi No:456, 34744 Bostancı',
                'phone': '0216 678 90 12',
                'il': 'İstanbul',
                'ilce': 'Kadıköy',
                'mahalle': 'Bostancı',
                'latitude': 40.961920,
                'longitude': 29.075440
            },

            # Şişli
            {
                'name': 'Mecidiyeköy Veteriner',
                'clinic_type': 'vet',
                'address': 'Mecidiyeköy Yolu No:89, 34394 Şişli',
                'phone': '0212 789 01 23',
                'il': 'İstanbul',
                'ilce': 'Şişli',
                'mahalle': 'Mecidiyeköy',
                'latitude': 41.069820,
                'longitude': 28.996640
            },
            {
                'name': 'Nişantaşı Pet Shop',
                'clinic_type': 'petshop',
                'address': 'Teşvikiye Caddesi No:34, 34365 Şişli',
                'phone': '0212 890 12 34',
                'il': 'İstanbul',
                'ilce': 'Şişli',
                'mahalle': 'Nişantaşı',
                'latitude': 41.050600,
                'longitude': 28.995800
            },

            # Sarıyer
            {
                'name': 'İstinye Veteriner Kliniği',
                'clinic_type': 'vet',
                'address': 'İstinye Bayırı No:12, 34460 Sarıyer',
                'phone': '0212 901 23 45',
                'il': 'İstanbul',
                'ilce': 'Sarıyer',
                'mahalle': 'İstinye',
                'latitude': 41.116920,
                'longitude': 29.044880
            },
            {
                'name': 'Tarabya Pet Care',
                'clinic_type': 'both',
                'address': 'Tarabya Sahil Yolu No:78, 34457 Sarıyer',
                'phone': '0212 012 34 56',
                'il': 'İstanbul',
                'ilce': 'Sarıyer',
                'mahalle': 'Tarabya',
                'latitude': 41.142280,
                'longitude': 29.052960
            },

            # Üsküdar
            {
                'name': 'Üsküdar Veteriner Merkezi',
                'clinic_type': 'vet',
                'address': 'Çengelköy İskele Caddesi No:45, 34684 Üsküdar',
                'phone': '0216 123 45 67',
                'il': 'İstanbul',
                'ilce': 'Üsküdar',
                'mahalle': 'Çengelköy',
                'latitude': 41.044720,
                'longitude': 29.072960
            },
            {
                'name': 'Kuzguncuk Pet Shop',
                'clinic_type': 'petshop',
                'address': 'İcadiye Bağlarbaşı Caddesi No:23, 34674 Üsküdar',
                'phone': '0216 234 56 78',
                'il': 'İstanbul',
                'ilce': 'Üsküdar',
                'mahalle': 'Kuzguncuk',
                'latitude': 41.020280,
                'longitude': 29.040560
            },

            # Beyoğlu
            {
                'name': 'Taksim Veteriner',
                'clinic_type': 'vet',
                'address': 'İstiklal Caddesi No:123, 34433 Beyoğlu',
                'phone': '0212 345 67 89',
                'il': 'İstanbul',
                'ilce': 'Beyoğlu',
                'mahalle': 'Taksim',
                'latitude': 41.036640,
                'longitude': 28.983600
            },
            {
                'name': 'Cihangir Pet Center',
                'clinic_type': 'petshop',
                'address': 'Sıraselviler Caddesi No:56, 34433 Beyoğlu',
                'phone': '0212 456 78 90',
                'il': 'İstanbul',
                'ilce': 'Beyoğlu',
                'mahalle': 'Cihangir',
                'latitude': 41.034160,
                'longitude': 28.982560
            },
        ]

        created_count = 0
        for clinic_data in clinics_data:
            Clinic.objects.create(**clinic_data)
            created_count += 1

        self.stdout.write(
            self.style.SUCCESS(f'✅ Successfully created {created_count} clinics with real coordinates!')
        )
        self.stdout.write(
            self.style.SUCCESS(f'   Districts: Beşiktaş, Kadıköy, Şişli, Sarıyer, Üsküdar, Beyoğlu')
        )
        self.stdout.write(
            self.style.SUCCESS(f'   All clinics have latitude/longitude for OpenStreetMap!')
        )