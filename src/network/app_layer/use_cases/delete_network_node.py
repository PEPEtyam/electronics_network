from src.network.domain.abc_repositories.abc_network_node import \
    INetworkNodeRepository


class DeleteNetworkNodeUseCase:

    def __init__(self, repository: INetworkNodeRepository):
        self._repository = repository

    def execute(self, node_id: int) -> None:
        self._repository.delete(node_id)