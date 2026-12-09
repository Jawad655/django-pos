from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('pos', '0013_remove_branch_column'),
    ]

    operations = [
        migrations.RunSQL(
            """
            DO $$ BEGIN
                IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'pos_menuitem') THEN
                    ALTER TABLE pos_menuitem DROP COLUMN IF EXISTS branch_id;
                END IF;
            END $$;
            """,
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]