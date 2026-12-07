from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("activity", "0001_initial"),
    ]

    operations = [
        migrations.DeleteModel(
            name="SiteVisit",
        ),
    ]
