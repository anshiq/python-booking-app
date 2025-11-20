import logging

from app.payment.payment_provider import PaymentProvider, PaymentService

logger = logging.getLogger(__name__)


class PhonePePaymentProvider(PaymentService):
    def process_payment(self, amount: int):
        logger.info(f"Processing payment of Rs. {amount} through Phonepe")

    def get_payment_provider(self) -> PaymentProvider:
        return PaymentProvider.PHONEPE
