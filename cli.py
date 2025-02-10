"""Console script for asset_tagging."""

import fire


def help() -> None:
    print("asset_tagging")
    print("=" * len("asset_tagging"))
    print("Asset Tagging Pipeline for Series AI")

def main() -> None:
    fire.Fire({
        "help": help
    })


if __name__ == "__main__":
    main() # pragma: no cover
