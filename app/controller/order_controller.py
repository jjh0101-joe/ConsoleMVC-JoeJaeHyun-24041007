import itertools

from app.model.order import Order
from app.model.repository import OrderRepository, SampleRepository
from app.view.console_view import ConsoleView


class OrderController:
    """주문 접수/조회 흐름을 제어. Model과 View를 중개한다."""

    _id_counter = itertools.count(1)

    def __init__(
        self,
        view: ConsoleView,
        order_repository: OrderRepository,
        sample_repository: SampleRepository,
    ) -> None:
        self._view = view
        self._order_repository = order_repository
        self._sample_repository = sample_repository

    def place_order(self) -> None:
        data = self._view.read_new_order_input()

        if self._sample_repository.find_by_id(data["sample_id"]) is None:
            self._view.show_error(f"존재하지 않는 시료 ID입니다: {data['sample_id']}")
            return

        order = Order(
            order_id=f"ORD-{next(self._id_counter):04d}",
            customer_name=data["customer_name"],
            sample_id=data["sample_id"],
            quantity=data["quantity"],
        )
        self._order_repository.add(order)
        self._view.show_message(f"주문이 접수되었습니다: {order.order_id} (상태: {order.status.value})")

    def show_order_list(self) -> None:
        orders = self._order_repository.find_all()
        self._view.show_orders(orders)

    # TODO: 주문 승인/거절, 생산라인 스케줄링, 출고 처리는 메인 프로젝트(SampleOrderSystem)에서 구현.
