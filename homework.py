from typing import List, Dict, Tuple
from dataclasses import dataclass


# ==================================================
# Task 1. Min / Max (Divide & Conquer)
# ==================================================

def find_min_max(arr: List[int]) -> Tuple[int, int]:
    if not arr:
        raise ValueError("Масив не може бути порожнім")

    def recursive(left: int, right: int) -> Tuple[int, int]:
        if left == right:
            return arr[left], arr[left]

        if right == left + 1:
            return (arr[left], arr[right]) if arr[left] <= arr[right] else (arr[right], arr[left])

        mid = (left + right) // 2
        min1, max1 = recursive(left, mid)
        min2, max2 = recursive(mid + 1, right)

        return min(min1, min2), max(max1, max2)

    return recursive(0, len(arr) - 1)


# ==================================================
# Task 2. Optimizing the 3D printer queue
# ==================================================

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    printer = PrinterConstraints(
        max_volume=constraints["max_volume"],
        max_items=constraints["max_items"]
    )

    jobs = [
        PrintJob(
            id=job["id"],
            volume=job["volume"],
            priority=job["priority"],
            print_time=job["print_time"]
        )
        for job in print_jobs
    ]

    jobs.sort(key=lambda x: x.priority)

    print_order = []
    total_time = 0
    i = 0

    while i < len(jobs):
        current_priority = jobs[i].priority
        same_priority_jobs = []

        while i < len(jobs) and jobs[i].priority == current_priority:
            same_priority_jobs.append(jobs[i])
            i += 1

        batch_volume = 0
        batch_items = 0
        batch_time = 0

        for job in same_priority_jobs:
            if (
                batch_items + 1 > printer.max_items
                or batch_volume + job.volume > printer.max_volume
            ):
                total_time += batch_time
                batch_volume = 0
                batch_items = 0
                batch_time = 0

            batch_volume += job.volume
            batch_items += 1
            batch_time = max(batch_time, job.print_time)
            print_order.append(job.id)

        total_time += batch_time

    return {
        "print_order": print_order,
        "total_time": total_time
    }


def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Test 1:", optimize_printing(test1_jobs, constraints))
    print("Test 2:", optimize_printing(test2_jobs, constraints))
    print("Test 3:", optimize_printing(test3_jobs, constraints))


if __name__ == "__main__":
    test_printing_optimization()
