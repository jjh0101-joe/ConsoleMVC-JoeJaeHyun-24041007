from app.model.repository import SampleRepository
from app.model.sample import Sample
from app.view.console_view import ConsoleView


class SampleController:
    """시료 등록/조회 흐름을 제어. Model과 View를 중개한다."""

    def __init__(self, view: ConsoleView, sample_repository: SampleRepository) -> None:
        self._view = view
        self._sample_repository = sample_repository

    def register_sample(self) -> None:
        data = self._view.read_new_sample_input()

        if self._sample_repository.find_by_id(data["sample_id"]) is not None:
            self._view.show_error(f"이미 존재하는 시료 ID입니다: {data['sample_id']}")
            return

        sample = Sample(**data)
        self._sample_repository.add(sample)
        self._view.show_message(f"시료가 등록되었습니다: {sample.sample_id}")

    def show_sample_list(self) -> None:
        samples = self._sample_repository.find_all()
        self._view.show_samples(samples)
