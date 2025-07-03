from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('core', '0001_initial'),
# adapte le nom de ta dernière migration ici
    ]

    operations = [
        migrations.AddField(
            model_name='cours',
            name='niveau',
            field=models.CharField(max_length=50, default='N/A'),
            preserve_default=False,
        ),
    ]
