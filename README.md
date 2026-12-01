# Package Damage Classifier

A small educational AI project that classifies a package as likely intact or damaged from impact force, humidity, and box age using a Decision Tree.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python package_damage.py --impact 3 --humidity 45 --age 10
```

## Test

```bash
python -m unittest test_package_damage.py
```

The dataset is synthetic and for learning only; it is not a shipping-quality inspection system.
