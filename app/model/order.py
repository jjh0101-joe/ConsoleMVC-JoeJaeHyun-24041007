from dataclasses import dataclass, field

from app.model.enums import OrderStatus


@dataclass
class Order:
    """주문(Order) 데이터 모델."""

    order_id: str
    customer_name: str
    sample_id: str
    quantity: int
    status: OrderStatus = field(default=OrderStatus.RESERVED)
