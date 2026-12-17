"""Optional interactive Streamlit explorer for Refugia outputs."""

from __future__ import annotations


def main() -> None:
    import streamlit as st

    from refugia.config import load_config

    cfg = load_config()
    st.set_page_config(page_title="Refugia — Climate Refugia Explorer", layout="wide")
    st.title("Refugia: Climate Refugia for Turkey's Endemic Species")
    st.caption(f"Target species: `{cfg.species.target}` | Resolution: `{cfg.climate.resolution}`")
    st.info("Run the pipeline (`make data && make train && make project`) to populate maps.")


if __name__ == "__main__":
    main()
