"""Simple travel budget breakdown helper used by the Travel Guide Agent."""

from dataclasses import dataclass


@dataclass(frozen=True)
class BudgetItem:
    category: str
    amount_cny: float


def summarize_budget(items: list[BudgetItem], buffer_ratio: float = 0.1) -> dict[str, float]:
    subtotal = sum(item.amount_cny for item in items)
    contingency = round(subtotal * buffer_ratio, 2)
    return {
        "subtotal_cny": round(subtotal, 2),
        "contingency_cny": contingency,
        "total_cny": round(subtotal + contingency, 2),
    }


if __name__ == "__main__":
    sample = [
        BudgetItem("transport", 680),
        BudgetItem("lodging", 720),
        BudgetItem("food", 420),
        BudgetItem("tickets", 180),
    ]
    print(summarize_budget(sample))
