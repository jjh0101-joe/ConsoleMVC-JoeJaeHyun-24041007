from enum import Enum


class OrderStatus(Enum):
    """주문 상태 라이프사이클 (RESERVED -> REJECTED / PRODUCING / CONFIRMED -> RELEASE)."""

    RESERVED = "RESERVED"      # 주문 접수
    REJECTED = "REJECTED"      # 주문 거절
    PRODUCING = "PRODUCING"    # 생산 요청 (생산 라인 대기/진행)
    CONFIRMED = "CONFIRMED"    # 출고 준비 완료
    RELEASE = "RELEASE"        # 출고 완료
