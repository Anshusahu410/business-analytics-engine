
from cli import parse_arguments


def test_default_mode():
    args = parse_arguments([])

    assert args.mode == "business"


def test_retail_mode():
    args = parse_arguments(["--mode", "retail"])

    assert args.mode == "retail"


def test_business_mode():
    args = parse_arguments(["--mode", "business"])

    assert args.mode == "business"
