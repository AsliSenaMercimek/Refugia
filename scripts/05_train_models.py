"""Step 05: Train SDMs with spatial block cross-validation and build ensemble."""

from __future__ import annotations

from refugia.config import load_config


def main() -> None:
    cfg = load_config()
    print(f"[05_train_models] Algorithms: {cfg.modeling.algorithms}")
    raise NotImplementedError("Implement SDM training and spatial CV in Milestone 4.")


if __name__ == "__main__":
    main()
