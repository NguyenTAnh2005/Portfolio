from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from seed.account import account
from seed.info import info
from seed.timeline import list_timnelines
from seed.project import list_projects
from seed.achieve import list_achieves
from seed.config import list_configs

def _seed_account():
    account_table = sa.table(
        'account',
        sa.column('name', sa.String),
        sa.column('password', sa.String),
        sa.column('email', sa.String),
        sa.column('role', sa.Enum('ADMIN', 'CLIENT', name='roletype', create_type=False)),
    )
    op.bulk_insert(account_table,[account])


def _seed_info():
    info_table = sa.table(
        'info',
        sa.column('fullname', sa.String),
        sa.column('hometown', sa.String),
        sa.column('gender', sa.Boolean),
        sa.column('major', sa.String),
        sa.column('techstack', postgresql.JSONB(astext_type=sa.Text())),
        sa.column('intro', sa.Text),
        sa.column('contact', postgresql.JSONB(astext_type=sa.Text())),
        sa.column('bio', sa.String),
    )

    op.bulk_insert(info_table,[info])


def _seed_timeline():
    timeline_table = sa.table(
        'timeline',
        sa.column('title', sa.String),
        sa.column('organization', sa.String),
        sa.column('desc', sa.Text),
        sa.column('start_end', sa.String),
        sa.column('sort_order', sa.Integer),
        sa.column('img_url', sa.String),
        sa.column('img_public_id', sa.String),
    )
    
    op.bulk_insert(timeline_table,list_timnelines)


def _seed_project():
    project_table = sa.table(
        'project',
        sa.column('title', sa.String),
        sa.column('desc', sa.Text),
        sa.column('project_url', sa.String),
        sa.column('list_tech', sa.ARRAY(sa.String)),
        sa.column('list_lang', sa.ARRAY(sa.String)),
        sa.column('created_at', sa.DateTime),
        sa.column('last_updated', sa.DateTime),
        sa.column('img_url', sa.String),
        sa.column('img_public_id', sa.String),
    )
    op.bulk_insert(project_table,list_projects)


def _seed_achievement():
    achievement_table = sa.table(
        'achievement',
        sa.column('title', sa.String),
        sa.column('desc', sa.Text),
        sa.column('achieved_at', sa.DateTime),
        sa.column('img_url', sa.String),
        sa.column('img_public_id', sa.String),
    )
    
    op.bulk_insert(achievement_table, list_achieves)


def _seed_config():
    config_table = sa.table(
        'config',
        sa.column('name', sa.String),
        sa.column('value', postgresql.JSONB(astext_type=sa.Text())),
    )
    op.bulk_insert(config_table, list_configs)


# RUNNER 
def run_all_seeds():
    _seed_account()
    _seed_info()
    _seed_timeline()
    _seed_project()
    _seed_achievement()
    _seed_config()


def run_downgrade():
    op.execute("DELETE FROM ACCOUNT;")
    op.execute("DELETE FROM INFO;")
    op.execute("DELETE FROM TIMELINE;")
    op.execute("DELETE FROM PROJECT;")
    op.execute("DELETE FROM ACHIEVEMENT;")
    op.execute("DELETE FROM SYSTEM_CONFIG;")