from database import engine, get_db, Base
from schema import InventoryCreate, InventoryResponse
from UserService import register

from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post(
    "/inventories",
    response_model=InventoryResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_inventory(inven: InventoryCreate, db: Session = Depends(get_db)):
    check = register(inven, db)
    if check == 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng",
        )
    return check
