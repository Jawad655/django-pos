from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('pos', '0012_order_customer_name_order_customer_phone'),
    ]

    operations = [
        migrations.RunSQL(
            "ALTER TABLE pos_category DROP COLUMN IF EXISTS branch_id;",
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]