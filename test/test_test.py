import pytest
from Computer_prac import add, orderNumbers, bank

@pytest.mark.parametrize("number_1, number_2, result",[
    (10, 10, 20),
    (28,28, 56),
    (50,50,100)
])

def test_add(number_1, number_2, result):

    assert add(number_1, number_2) == result



@pytest.fixture
def first_order():
    orderNumbers.append(1)
    return 1

@pytest.fixture
def second_order(first_order):
    orderNumbers.append([first_order], 2)

@pytest.fixture
def third_order(first_order, second_order):
    orderNumbers.append([first_order, second_order], 5)


def orders(first_order, second_order, third_order):
    assert [first_order,second_order, third_order] == [1,2,5]


@pytest.fixture(scope="function")
def bank_features():
    return bank(0)  

@pytest.fixture(scope="function")
def bank_balance():
    return bank(100)


@pytest.mark.parametrize("cashIn, cashOut, expected", [
    (400, 350, 50),
    (1000, 500, 500),
    (400, 300, 100)
])

def test_checkBalance(bank_features, cashIn, cashOut, expected):

    bank_features.deposit(cashIn)
    bank_features.withdraw(cashOut)
    assert bank_features.balance == expected


def test_bank_exception(bank_balance):

    with pytest.raises(ValueError):
        bank_balance.withdraw(400)






