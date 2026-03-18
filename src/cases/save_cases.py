from src.cases.case1 import save_case1
from src.cases.case2 import save_case2
from src.cases.case3 import save_case3
from src.cases.case4 import save_case4

def save_all_cases() -> None:
    save_case1()
    save_case2()
    save_case3()
    save_case4()

if __name__ == "__main__":
    save_all_cases()
