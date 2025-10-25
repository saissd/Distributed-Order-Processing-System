from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import AsyncSessionLocal
from app.models.models import Customer, Merchant, Dasher, Order, Assignment
from app.schemas.schemas import CustomerCreate, MerchantCreate, DasherCreate, OrderCreate

router = APIRouter()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

@router.get("/health")
async def health():
    return {"status": "ok"}

@router.post("/customers")
async def create_customer(body: CustomerCreate, db: AsyncSession = Depends(get_db)):
    db.add(Customer(name=body.name, email=body.email))
    await db.commit()
    return {"message": "created"}

@router.post("/merchants")
async def create_merchant(body: MerchantCreate, db: AsyncSession = Depends(get_db)):
    db.add(Merchant(name=body.name, address=body.address))
    await db.commit()
    return {"message": "created"}

@router.post("/dashers")
async def create_dasher(body: DasherCreate, db: AsyncSession = Depends(get_db)):
    db.add(Dasher(name=body.name, vehicle=body.vehicle))
    await db.commit()
    return {"message": "created"}

@router.post("/orders")
async def create_order(body: OrderCreate, db: AsyncSession = Depends(get_db)):
    for model, id_ in [(Customer, body.customer_id), (Merchant, body.merchant_id)]:
        res = await db.execute(select(model).where(model.id == id_))
        if not res.scalar_one_or_none():
            raise HTTPException(400, f"{model.__name__} {id_} not found")
    db.add(Order(customer_id=body.customer_id, merchant_id=body.merchant_id, items=body.items))
    await db.commit()
    return {"message": "order created"}

@router.post("/assignments/{order_id}")
async def assign_order(order_id: int, db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Dasher))
    dasher = res.scalars().first()
    if not dasher:
        raise HTTPException(400, "no dasher available")
    db.add(Assignment(order_id=order_id, dasher_id=dasher.id))
    await db.commit()
    return {"message": "assigned", "dasher_id": dasher.id}

@router.get("/orders/{order_id}")
async def get_order(order_id: int, db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Order).where(Order.id == order_id))
    order = res.scalar_one_or_none()
    if not order:
        raise HTTPException(404, "order not found")
    return {"id": order.id, "status": order.status, "items": order.items}
