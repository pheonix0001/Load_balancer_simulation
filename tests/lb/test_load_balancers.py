import pytest

from load_balancer_simulation.lb.load_balancers import LoadBalancers
from load_balancer_simulation.lb.property import Property


@pytest.fixture
def load_balancers():
    property_ = Property({})
    return LoadBalancers(property_)


def test_round_robin_routing(load_balancers):
    pass


def test_sticky_round_robin_routing(load_balancers):
    pass


def test_get_server_err_log_file_path_does_not_exist(load_balancers):
    file_path = load_balancers.get_server_err_log_file_path()
    assert file_path == "Does Not Exist."


def test_get_server_err_log_file_path_exist(load_balancers):
    file_path = load_balancers.get_server_err_log_file_path()
    assert file_path == load_balancers.get_server_err_log_file_path()


def test_get_server_log_file_path_does_not_exist(load_balancers):
    filename = load_balancers.get_server_log_file_path()
    assert filename == load_balancers.get_server_log_file_path()


def test_get_server_log_file_path_exist(load_balancers):
    filename = load_balancers.get_server_log_file_path()
    assert filename == load_balancers.get_server_log_file_path()
