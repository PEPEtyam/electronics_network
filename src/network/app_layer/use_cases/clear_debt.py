from src.network.domain.abc_repositories.abc_network_node import \
    INetworkNodeRepository
from src.network.domain.services.debt_service import DebtService


class ClearDebtUseCase:

    def __init__(self, repository: INetworkNodeRepository):
        self._repository = repository

    def execute(self, node_ids: list[int]) -> None:
        debt_service = DebtService(self._repository)
        debt_service.clear_debt_bulk(node_ids)