from src.network.domain.abc_repositories.abc_network_node import \
    INetworkNodeRepository


class DebtService:
    def __init__(self, repository: INetworkNodeRepository):
        self._repository = repository

    def clear_debt_for_node(self, node_id: int) -> None:
        self._repository.clear_debt(node_id)

    def clear_debt_bulk(self, node_ids: list[int]) -> None:
        self._repository.bulk_clear_debts(node_ids)

    @staticmethod
    def should_execute_async(node_ids: list[int]) -> bool:
        return len(node_ids) > 20