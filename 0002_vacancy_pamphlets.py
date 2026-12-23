# Generated for M.K Travel and Trade Centre pamphlet uploads.
from django.db import migrations, models
import django.core.validators

class Migration(migrations.Migration):
    dependencies = [('recruitment', '0001_initial')]
    operations = [
        migrations.AddField(
            model_name='vacancy', name='pamphlet_image',
            field=models.ImageField(blank=True, null=True, upload_to='job_pamphlets/images/'),
        ),
        migrations.AddField(
            model_name='vacancy', name='pamphlet_pdf',
            field=models.FileField(blank=True, null=True, upload_to='job_pamphlets/pdfs/', validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['pdf'])]),
        ),
    ]
