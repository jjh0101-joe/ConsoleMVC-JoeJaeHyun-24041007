from typing import List

from app.model.order import Order
from app.model.sample import Sample


class ConsoleView:
    """콘솔 입출력만 담당. 비즈니스 로직을 포함하지 않는다."""

    # ---- 메뉴 ----
    def show_main_menu(self) -> None:
        print("\n===== S-Semi 시료 생산주문관리 시스템 =====")
        print("1. 시료 등록")
        print("2. 시료 목록 조회")
        print("3. 주문 접수")
        print("4. 주문 목록 조회")
        print("0. 종료")

    def read_menu_choice(self) -> str:
        return input("메뉴를 선택하세요: ").strip()

    # ---- 시료 관련 입출력 ----
    def read_new_sample_input(self) -> dict:
        sample_id = input("시료 ID: ").strip()
        name = input("시료 이름: ").strip()
        avg_time = float(input("평균 생산시간: ").strip())
        yield_rate = float(input("수율(0.0~1.0): ").strip())
        return {
            "sample_id": sample_id,
            "name": name,
            "avg_production_time": avg_time,
            "yield_rate": yield_rate,
        }

    def show_samples(self, samples: List[Sample]) -> None:
        print("\n-- 시료 목록 --")
        if not samples:
            print("등록된 시료가 없습니다.")
            return
        for s in samples:
            print(f"[{s.sample_id}] {s.name} | 수율: {s.yield_rate} | 재고: {s.stock}")

    # ---- 주문 관련 입출력 ----
    def read_new_order_input(self) -> dict:
        customer_name = input("고객명: ").strip()
        sample_id = input("주문할 시료 ID: ").strip()
        quantity = int(input("수량: ").strip())
        return {
            "customer_name": customer_name,
            "sample_id": sample_id,
            "quantity": quantity,
        }

    def show_orders(self, orders: List[Order]) -> None:
        print("\n-- 주문 목록 --")
        if not orders:
            print("등록된 주문이 없습니다.")
            return
        for o in orders:
            print(f"[{o.order_id}] {o.customer_name} | 시료: {o.sample_id} | "
                  f"수량: {o.quantity} | 상태: {o.status.value}")

    # ---- 공통 메시지 ----
    def show_message(self, message: str) -> None:
        print(message)

    def show_error(self, message: str) -> None:
        print(f"[오류] {message}")
