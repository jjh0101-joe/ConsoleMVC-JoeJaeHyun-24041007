from app.controller.order_controller import OrderController
from app.controller.sample_controller import SampleController
from app.model.repository import OrderRepository, SampleRepository
from app.view.console_view import ConsoleView


class AppController:
    """메인 메뉴 루프를 담당하고 각 하위 컨트롤러로 라우팅한다."""

    def __init__(self) -> None:
        self._view = ConsoleView()

        sample_repository = SampleRepository()
        order_repository = OrderRepository()

        self._sample_controller = SampleController(self._view, sample_repository)
        self._order_controller = OrderController(self._view, order_repository, sample_repository)

        self._actions = {
            "1": self._sample_controller.register_sample,
            "2": self._sample_controller.show_sample_list,
            "3": self._order_controller.place_order,
            "4": self._order_controller.show_order_list,
        }

    def run(self) -> None:
        while True:
            self._view.show_main_menu()
            choice = self._view.read_menu_choice()

            if choice == "0":
                self._view.show_message("프로그램을 종료합니다.")
                break

            action = self._actions.get(choice)
            if action is None:
                self._view.show_error("잘못된 메뉴 선택입니다.")
                continue

            try:
                action()
            except ValueError as e:
                self._view.show_error(f"입력값이 올바르지 않습니다: {e}")
