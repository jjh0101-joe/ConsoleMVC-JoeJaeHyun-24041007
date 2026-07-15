from typing import Dict, List, Optional

from app.model.order import Order
from app.model.sample import Sample


class SampleRepository:
    """시료 데이터 저장/조회를 담당 (PoC 단계: 인메모리 구현)."""

    def __init__(self) -> None:
        self._samples: Dict[str, Sample] = {}

    def add(self, sample: Sample) -> None:
        self._samples[sample.sample_id] = sample

    def find_by_id(self, sample_id: str) -> Optional[Sample]:
        return self._samples.get(sample_id)

    def find_all(self) -> List[Sample]:
        return list(self._samples.values())


class OrderRepository:
    """주문 데이터 저장/조회를 담당 (PoC 단계: 인메모리 구현)."""

    def __init__(self) -> None:
        self._orders: Dict[str, Order] = {}

    def add(self, order: Order) -> None:
        self._orders[order.order_id] = order

    def find_by_id(self, order_id: str) -> Optional[Order]:
        return self._orders.get(order_id)

    def find_all(self) -> List[Order]:
        return list(self._orders.values())
