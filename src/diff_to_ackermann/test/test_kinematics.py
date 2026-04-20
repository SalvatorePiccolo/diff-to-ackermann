import pytest
from diff_to_ackermann.conversion_node import DiffToAckermann


@pytest.fixture
def node():
    node_instance = DiffToAckermann.__new__(DiffToAckermann)
    node_instance.wheelbase = 0.55
    node_instance.max_steer = 0.6458
    node_instance.deadzone = 0.03
    return node_instance


def test_straight(node):
    """Test that steer angle is 0 if straight motion."""
    result = node.calculate_steer_angle(1.0, 0.0)
    assert result == pytest.approx(0.0)


def test_clamping_logic(node):
    """Test steer angle's clamping."""
    clamped_pos = node.calculate_steer_angle(0.1, 2.0)
    assert clamped_pos == node.max_steer

    clamped_neg = node.calculate_steer_angle(0.1, -2.0)
    assert clamped_neg == -node.max_steer


def test_reverse_consistency(node):
    """Test backward turn produces opposite steer angle of forward turn."""
    angle_forward = node.calculate_steer_angle(0.5, 0.5)
    angle_reverse = node.calculate_steer_angle(-0.5, 0.5)
    assert angle_forward == pytest.approx(-angle_reverse)
