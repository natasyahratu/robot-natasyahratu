"""Kontroler PID sederhana untuk kecepatan motor."""

DEFAULT_GAINS = {"kp": 1.2, "ki": 0.4, "kd": 0.05}


class PID:
    """PID dengan batas output (saturasi) dan anti-windup."""

    def __init__(self, kp, ki, kd, out_min=-100.0, out_max=100.0,
                 integral_limit=None):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.out_min = out_min
        self.out_max = out_max
        self.integral_limit = integral_limit
        self._integral = 0.0
        self._prev_error = 0.0

    def reset(self):
        """Kembalikan state internal ke nol."""
        self._integral = 0.0
        self._prev_error = 0.0

    def update(self, setpoint, measurement, dt):
        """Hitung output kontrol untuk satu langkah waktu dt (detik)."""
        if dt <= 0:
            raise ValueError("dt harus > 0")

        error = setpoint - measurement
        self._integral += error * dt

        # anti-windup: batasi akumulasi integral (integral clamping)
        if self.integral_limit is not None:
            lim = self.integral_limit
            self._integral = max(-lim, min(lim, self._integral))

        derivative = (error - self._prev_error) / dt
        self._prev_error = error

        output = self.kp * error + self.ki * self._integral + self.kd * derivative
        return max(self.out_min, min(self.out_max, output))
