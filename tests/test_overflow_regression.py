from password_generator import calculate_entropy, estimate_crack_time


def test_high_entropy_no_overflow():
    entropy = calculate_entropy(200, 94)
    assert entropy > 1024
    assert estimate_crack_time(entropy) == "practically infinite"
