from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0006_teacher'),
        ('teachers', '0001_initial'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.DeleteModel(
                    name='Teacher',
                ),
            ],
            database_operations=[],
        ),
    ]
