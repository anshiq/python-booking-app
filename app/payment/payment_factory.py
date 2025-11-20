from typing import Dict, Optional

from app.payment.payment_provider import PaymentProvider, PaymentService


class PaymentProviderFactory:
    _providers: Dict[PaymentProvider, PaymentService] = {}

    @classmethod
    def register(cls, provider: PaymentProvider, service: PaymentService):
        cls._providers[provider] = service

    @classmethod
    def get_payment_processor(cls, payment_provider: PaymentProvider) -> Optional[PaymentService]:
        return cls._providers.get(payment_provider)
