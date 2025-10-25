from alembic import op
import sqlalchemy as sa

revision = '0001_init'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table('customers',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(100), nullable=False),
        sa.Column('email', sa.String(120), unique=True, nullable=False),
    )
    op.create_table('merchants',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(120), nullable=False),
        sa.Column('address', sa.String(200), nullable=False),
    )
    op.create_table('dashers',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(100), nullable=False),
        sa.Column('vehicle', sa.String(50), nullable=True),
    )
    op.create_table('orders',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('customer_id', sa.Integer, sa.ForeignKey('customers.id'), nullable=False),
        sa.Column('merchant_id', sa.Integer, sa.ForeignKey('merchants.id'), nullable=False),
        sa.Column('status', sa.String(30), nullable=False, server_default='created'),
        sa.Column('items', sa.Text, nullable=False),
        sa.Column('created_at', sa.DateTime, server_default=sa.func.now())
    )
    op.create_table('assignments',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('order_id', sa.Integer, sa.ForeignKey('orders.id'), nullable=False, unique=True),
        sa.Column('dasher_id', sa.Integer, sa.ForeignKey('dashers.id'), nullable=False),
        sa.Column('assigned_at', sa.DateTime, server_default=sa.func.now())
    )

def downgrade() -> None:
    op.drop_table('assignments')
    op.drop_table('orders')
    op.drop_table('dashers')
    op.drop_table('merchants')
    op.drop_table('customers')
