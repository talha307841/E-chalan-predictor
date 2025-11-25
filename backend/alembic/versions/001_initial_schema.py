"""Initial schema

Revision ID: 001_initial
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql
from geoalchemy2 import Geography

# revision identifiers, used by Alembic.
revision = '001_initial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Enable PostGIS extension
    op.execute('CREATE EXTENSION IF NOT EXISTS postgis;')
    
    # Create cameras table
    op.create_table(
        'cameras',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('name', sa.Text(), nullable=True),
        sa.Column('type', sa.String(50), nullable=True),
        sa.Column('geom', Geography(geometry_type='POINT', srid=4326), nullable=False),
        sa.Column('radius_m', sa.Integer(), nullable=True, server_default='50'),
        sa.Column('speed_limit_kmph', sa.Integer(), nullable=True),
        sa.Column('enforcement_hours', sa.Text(), nullable=True),
        sa.Column('source', sa.String(50), nullable=True),
        sa.Column('confidence', sa.Float(), nullable=True, server_default='1.0'),
        sa.Column('last_verified', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
    )
    
    # Create spatial index on cameras.geom
    op.execute('CREATE INDEX idx_cameras_geom ON cameras USING GIST(geom);')
    
    # Create telemetry_points table
    op.create_table(
        'telemetry_points',
        sa.Column('id', sa.BigInteger(), primary_key=True, autoincrement=True),
        sa.Column('device_hash', sa.String(64), nullable=False),
        sa.Column('trip_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('ts', sa.DateTime(), nullable=False),
        sa.Column('lat', sa.Float(), nullable=False),
        sa.Column('lng', sa.Float(), nullable=False),
        sa.Column('speed_kmph', sa.Float(), nullable=True),
        sa.Column('heading', sa.Float(), nullable=True),
        sa.Column('accel', sa.Float(), nullable=True),
        sa.Column('extra', postgresql.JSONB(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
    )
    
    # Create indexes on telemetry_points
    op.create_index('idx_telemetry_trip', 'telemetry_points', ['trip_id'])
    op.create_index('idx_telemetry_device', 'telemetry_points', ['device_hash'])
    op.create_index('idx_telemetry_ts', 'telemetry_points', ['ts'])


def downgrade() -> None:
    op.drop_index('idx_telemetry_ts', table_name='telemetry_points')
    op.drop_index('idx_telemetry_device', table_name='telemetry_points')
    op.drop_index('idx_telemetry_trip', table_name='telemetry_points')
    op.drop_table('telemetry_points')
    op.drop_index('idx_cameras_geom', table_name='cameras')
    op.drop_table('cameras')
    op.execute('DROP EXTENSION IF EXISTS postgis;')

