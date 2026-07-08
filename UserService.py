from models import InventoryModel
from schema import InventoryCreate
from sqlalchemy.orm import Session


def register(inven: InventoryCreate, db: Session):
    check = (
        db.query(InventoryModel)
        .filter(InventoryModel.warehouse_code == inven.warehouse_code)
        .first()
    )

    if check is not None:
        return 1

    new_inven = InventoryModel(
        warehouse_code=inven.warehouse_code,
        location=inven.location,
    )
    db.add(new_inven)
    db.commit()
    db.refresh(new_inven)

    return new_inven
