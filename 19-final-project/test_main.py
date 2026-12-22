import tempfile
from pathlib import Path

from main import amount, total, save, load

# Validation tests
assert amount("0") is None
assert amount("-5") is None
assert amount("abc") is None
assert amount("250") == 250

# Calculation tests
assert total([]) == 0
assert total([100, 250]) == 350

# Persistence tests in a separate test folder
test_folder = Path("test_data")
test_folder.mkdir(exist_ok=True)

test_path = test_folder / "test_expenses.txt"

save(test_path, [100, 250, 50])

restored = load(test_path)

assert restored == [100, 250, 50]
assert total(restored) == 400

print("OK")