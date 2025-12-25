## Mark.yml
name: Unit tests

on:
  push:

jobs:
  test:
    name: Run unit tests (${{ matrix.os }})
    runs-on: ${{ matrix.os }}

    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        shell: bash
        run: |
          python -m pip install --upgrade pip
          if [[ -f "requirements.txt" ]]; then
            pip install -r requirements.txt
          fi
          pip install pytest

      - name: Run tests
        run: pytest -q



## GitHub Actions

После каждого push автоматически запускаются unit-тесты
на runner’ах ubuntu-latest и windows-latest.

![Результаты выполнения workflow](screenshots/screen.png)
