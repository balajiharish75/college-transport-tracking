"""initial schema

Revision ID: 001_initial_schema
Revises: 
Create Date: 2026-04-19 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '001_initial_schema'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'vehicle_telemetry',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('vehicle_id', sa.String(), nullable=False),
        sa.Column('timestamp', sa.DateTime(), nullable=False),
        sa.Column('latitude', sa.Float(), nullable=False),
        sa.Column('longitude', sa.Float(), nullable=False),
        sa.Column('speed', sa.Float(), nullable=True),
        sa.Column('heading', sa.Float(), nullable=True),
        sa.Column('route_id', sa.String(), nullable=True),
        sa.Column('destination', sa.String(), nullable=True),
        sa.Column('occupancy', sa.Integer(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_vehicle_telemetry_id', 'vehicle_telemetry', ['id'])
    op.create_index('ix_vehicle_telemetry_vehicle_id', 'vehicle_telemetry', ['vehicle_id'])
    op.create_index('ix_vehicle_telemetry_timestamp', 'vehicle_telemetry', ['timestamp'])

def downgrade():
    op.drop_index('ix_vehicle_telemetry_timestamp', table_name='vehicle_telemetry')
    op.drop_index('ix_vehicle_telemetry_vehicle_id', table_name='vehicle_telemetry')
    op.drop_index('ix_vehicle_telemetry_id', table_name='vehicle_telemetry')
    op.drop_table('vehicle_telemetry')