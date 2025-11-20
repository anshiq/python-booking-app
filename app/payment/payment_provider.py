from enum import Enum
from abc import ABC, abstractmethod


class PaymentProvider(Enum):
    GPAY = "GPAY"
    PAYTM = "PAYTM"
    PHONEPE = "PHONEPE"
    STRIPE = "STRIPE"


class PaymentService(ABC):
    @abstractmethod
    def process_payment(self, amount: int):
        pass

    @abstractmethod
    def get_payment_provider(self) -> PaymentProvider:
        pass
