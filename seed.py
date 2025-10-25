import asyncio
from app.db.session import AsyncSessionLocal
from app.models.models import Customer, Merchant, Dasher

async def seed():
    async with AsyncSessionLocal() as db:
        db.add_all([
            Customer(name="Alice", email="alice@example.com"),
            Customer(name="Bob", email="bob@example.com"),
        ])
        db.add_all([
            Merchant(name="Pasta Place", address="123 Main St"),
            Merchant(name="Sushi Hub", address="456 Elm St"),
        ])
        db.add_all([
            Dasher(name="Charlie", vehicle="bike"),
            Dasher(name="Dana", vehicle="car"),
        ])
        await db.commit()
    print("Seeded sample data.")

if __name__ == "__main__":
    asyncio.run(seed())
