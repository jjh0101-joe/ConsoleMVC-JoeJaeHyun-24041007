from dataclasses import dataclass


@dataclass
class Sample:
    """시료(Sample) 데이터 모델."""

    sample_id: str
    name: str
    avg_production_time: float  # 평균 생산시간 (단위 생산 1건당)
    yield_rate: float           # 수율 (0.0 ~ 1.0)
    stock: int = 0              # 현재 재고 수량
