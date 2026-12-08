from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('pos', '0013_remove_branch_column'),
    ]

    operations = [
        migrations.RunSQL(
            """
            ALTER TABLE pos_category DROP COLUMN IF EXISTS branch_id;
            ALTER TABLE pos_menuitem DROP COLUMN IF EXISTS branch_id;
            ALTER TABLE pos_order DROP COLUMN IF EXISTS branch_id;
            ALTER TABLE pos_orderitem DROP COLUMN IF EXISTS branch_id;
            ALTER TABLE pos_stock DROP COLUMN IF EXISTS branch_id;
            ALTER TABLE pos_inventory DROP COLUMN IF EXISTS branch_id;
            """,
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]