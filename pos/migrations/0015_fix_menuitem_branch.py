from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('pos', '0014_remove_branch_all'),
    ]

    operations = [
        migrations.RunSQL(
            "ALTER TABLE pos_menuitem DROP COLUMN IF EXISTS branch_id;",
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]