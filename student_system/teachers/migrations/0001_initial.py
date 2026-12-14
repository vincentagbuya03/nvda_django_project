from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('students', '0006_teacher'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            state_operations=[
                migrations.CreateModel(
                    name='Teacher',
                    fields=[
                        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                        ('name', models.CharField(max_length=200)),
                        ('department', models.CharField(max_length=200)),
                        ('subject', models.CharField(max_length=200)),
                        ('email', models.EmailField(max_length=254, unique=True)),
                        ('teacher_id', models.CharField(blank=True, max_length=20, unique=True)),
                    ],
                    options={
                        'db_table': 'students_teacher',
                    },
                ),
            ],
            database_operations=[],
        ),
        migrations.AlterModelTable(
            name='teacher',
            table=None,
        ),
    ]
