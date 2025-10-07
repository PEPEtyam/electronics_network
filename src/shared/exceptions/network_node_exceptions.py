from rest_framework.exceptions import APIException


class NetworkNodeNotFound(APIException):
    status_code = 404
    default_detail = "Network node not found"
    default_code = "network_node_not_found"
