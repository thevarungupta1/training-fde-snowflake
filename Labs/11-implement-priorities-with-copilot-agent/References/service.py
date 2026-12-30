from models import Order

def overdue(hours: int, target: int) -> bool:
    return hours > target


def total(orders: list[dict]) -> int:
    # Sum completed work in whole INR. Missing or null cost counts as zero.
    return sum(o.get("cost") or 0 for o in orders if o["status"] == "Completed")


def queue(order: Order) -> str:
    return "urgent" if order.priority in ("High","Critical") else "standard"
