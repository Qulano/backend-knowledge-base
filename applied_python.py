from dataclasses import dataclass, field
from typing import Literal
from pydantic import BaseModel, Field, ValidationError



class InvalidAmountError(Exception):
    pass
def parse_payment(raw: str) -> float | None:
    try:
        sell = float(raw)
    except ValueError:
        print("Пришла не числовая строка")
        return None
    else:
        if sell <= 0:
            raise InvalidAmountError (f"Сумма должна быть больше нуля, сумма: {sell}")
        return sell
            
    finally:
        print("Попытка обработки заверешена")

amount_for_testing = ["1500", "abc", "-200", "350.5"]
for amount in amount_for_testing:
    try:
        func = parse_payment(amount)
        if func is not None:
            print(func)
    except InvalidAmountError as e:
        print(e)
        

@dataclass
class OrderDataClass():
    orders_id: int
    amount: float
    status: Literal["paid", "cancelled"]
    tags: list[str] = field(default_factory=list)
        
        
object_from_dataclass = OrderDataClass(1, "не чиcло", "unknown")
print(object_from_dataclass)


class OrderPydantic(BaseModel):
    orders_id: int = Field(gt=0),
    amount: float = Field(gt=0),
    status: Literal["paid", "cancelled"]
    tags: list[str] = Field(default_factory=list)

try:
    object_from_pydantic = OrderPydantic(orders_id=1, amount="1500.5", status="paid")
    print(object_from_pydantic)
except ValidationError as e:
    print(f"Заказ не прошел валидацию{e}")

try:
    object_from_pydantic = OrderPydantic(orders_id=1, amount="не число", status="unknown")
    print(object_from_pydantic)
except ValidationError as e:
    print(f"Заказ не прошел валидацию{e}")
    

