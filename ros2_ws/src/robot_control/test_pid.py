import pytest
from pid import PID


def test_proporsional():
    pid = PID(kp=2.0, ki=0.0, kd=0.0)
    # error = 10 - 4 = 6, output = 2 * 6 = 12
    assert pid.update(setpoint=10, measurement=4, dt=0.1) == 12.0


def test_output_tersaturasi():
    pid = PID(kp=100.0, ki=0.0, kd=0.0, out_min=-50, out_max=50)
    assert pid.update(10, 0, 0.1) == 50
    assert pid.update(-10, 0, 0.1) == -50


def test_dt_tidak_valid():
    pid = PID(kp=1.0, ki=0.0, kd=0.0)
    with pytest.raises(ValueError):
        pid.update(1, 0, 0)


def test_reset():
    pid = PID(kp=1.0, ki=1.0, kd=0.0)
    pid.update(10, 0, 1.0)
    pid.reset()
    assert pid._integral == 0.0
    assert pid._prev_error == 0.0


def test_anti_windup_membatasi_integral():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, integral_limit=5.0)
    for _ in range(1000):
        pid.update(10, 0, 0.1)
    assert pid._integral == pytest.approx(5.0)
