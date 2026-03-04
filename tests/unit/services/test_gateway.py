from urllib.parse import urlparse, parse_qs
from src.payment.service.gateway import PaymentGateway


def test_make_new_payment():
    amount = 199
    description = "Test Description"
    user_id = 42
    method = "card"
    provider = "provider1"

    payment_link = PaymentGateway.make_new_payment(
        amount=amount,
        description=description,
        user_id=user_id,
        method=method,
        provider=provider,
    )

    parsed = urlparse(payment_link)
    
    assert parsed.scheme == "https"
    assert parsed.netloc == "payment_link.com"
    
    query_params = parse_qs(parsed.query)
    
    assert query_params["amount"][0] == str(amount)
    assert query_params["desc"][0] == description
    assert query_params["user_id"][0] == str(user_id)
    assert query_params["method"][0] == method
    assert query_params["provider"][0] == provider
