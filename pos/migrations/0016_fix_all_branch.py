from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('pos', '0014_remove_branch_all'),
    ]

    operations = [
        migrations.RunSQL(
            """
            DO $$ BEGIN
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_category') THEN
                    ALTER TABLE pos_category DROP COLUMN IF EXISTS branch_id;
                END IF;
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_menuitem') THEN
                    ALTER TABLE pos_menuitem DROP COLUMN IF EXISTS branch_id;
                END IF;
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_order') THEN
                    ALTER TABLE pos_order DROP COLUMN IF EXISTS branch_id;
                END IF;
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_orderitem') THEN
                    ALTER TABLE pos_orderitem DROP COLUMN IF EXISTS branch_id;
                END IF;
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_table') THEN
                    ALTER TABLE pos_table DROP COLUMN IF EXISTS branch_id;
                END IF;
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_diningtable') THEN
                    ALTER TABLE pos_diningtable DROP COLUMN IF EXISTS branch_id;
                END IF;
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_dining_table') THEN
                    ALTER TABLE pos_dining_table DROP COLUMN IF EXISTS branch_id;
                END IF;
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_reservation') THEN
                    ALTER TABLE pos_reservation DROP COLUMN IF EXISTS branch_id;
                END IF;
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_stock') THEN
                    ALTER TABLE pos_stock DROP COLUMN IF EXISTS branch_id;
                END IF;
            END $$;
            """,
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]