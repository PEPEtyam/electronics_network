from src.network.domain.abc_repositories.abc_network_node import \
    INetworkNodeRepository
from src.network.domain.entities.network_node import NetworkNodeEntity


class GetNetworkNodesUseCase:

    def __init__(self, repository: INetworkNodeRepository):
        self._repository = repository

    def execute(self) -> list[NetworkNodeEntity]:
        return self._repository.get_all()