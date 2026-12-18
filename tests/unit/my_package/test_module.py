from my_package.module import hello_world, power


def test_hello_world() -> None:
    assert hello_world() == "Hello, World"

def test_power() -> None:
    # Fails mutation because this is a bad test
    assert power(2, 2) == 4  # noqa: PLR2004
