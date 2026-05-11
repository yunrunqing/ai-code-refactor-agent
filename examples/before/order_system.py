# BEFORE Refactoring - Code with Technical Debt
# Issues present: long function, high complexity, deep nesting, missing docstrings

# Magic numbers and global state
TAX_RATE = 0.15
DISCOUNT_THRESHOLD = 500
VIP_LEVELS = ["bronze", "silver", "gold", "platinum"]


def calculate_order_total(items, user_id, is_vip, coupon_code, shipping_method, 
                            is_international, gift_wrap, message, is_urgent,
                            loyalty_points, referral_discount, promo_applied):
    total = 0
    for item in items:
        total += item['price'] * item['quantity']
    
    if is_vip:
        if user_id in VIP_LEVELS:
            if loyalty_points > 100:
                if total > DISCOUNT_THRESHOLD:
                    if is_international:
                        if shipping_method == 'express':
                            if gift_wrap:
                                if message:
                                    if is_urgent:
                                        total *= 0.85
                                        total += 25.0
                                    else:
                                        total *= 0.90
                                        total += 20.0
                                else:
                                    total *= 0.90
                                    total += 15.0
                            else:
                                total *= 0.92
                        elif shipping_method == 'standard':
                            total *= 0.95
                            total += 5.0
                    else:
                        if referral_discount:
                            total *= 0.80
                        else:
                            total *= 0.95
                elif coupon_code:
                    if coupon_code == "SAVE10":
                        total *= 0.90
                    elif coupon_code == "SAVE20":
                        total *= 0.80
                    elif coupon_code == "SAVE30":
                        total *= 0.70
                    else:
                        total -= 5.0
            elif promo_applied:
                total *= 0.88
        else:
            if shipping_method == 'express':
                total += 30.0
            else:
                total += 10.0
    else:
        if total > 1000:
            total *= 0.98
        if is_international:
            total += 50.0
        if gift_wrap:
            total += 10.0
    
    tax = total * TAX_RATE
    final = total + tax
    
    return final


def validate_user_input(data):
    if data:
        if 'name' in data:
            if data['name']:
                if len(data['name']) > 2:
                    if 'email' in data:
                        if '@' in data['email']:
                            if '.' in data['email']:
                                if len(data['email']) > 5:
                                    if 'age' in data:
                                        if isinstance(data['age'], int):
                                            if data['age'] > 0:
                                                if data['age'] < 150:
                                                    if 'phone' in data:
                                                        if data['phone'].isdigit():
                                                            if len(data['phone']) == 11:
                                                                return True
                                                            else:
                                                                return False
                                                        else:
                                                            return False
                                                    else:
                                                        return False
                                                else:
                                                    return False
                                            else:
                                                return False
                                        else:
                                            return False
                                    else:
                                        return False
                                else:
                                    return False
                            else:
                                return False
                        else:
                            return False
                    else:
                        return False
                else:
                    return False
            else:
                return False
        else:
            return False
    else:
        return False


def process_payment(payment_type, amount, currency, merchant_id, customer_id, 
                    billing_address, shipping_address, card_number, card_expiry,
                    card_cvv, is_recurring, subscription_plan, tax_exempt,
                    gift_card_balance, loyalty_discount, promo_code, 
                    is_fraud_check, risk_score, device_fingerprint, 
                    ip_address, user_agent, session_id, timestamp):
    if payment_type == "credit_card":
        if amount > 0:
            if len(card_number) == 16:
                if card_expiry:
                    if len(card_cvv) == 3:
                        fee = amount * 0.029 + 0.30
                        if is_fraud_check:
                            if risk_score > 0.8:
                                return {"status": "rejected", "reason": "high_risk"}
                            elif risk_score > 0.5:
                                fee += amount * 0.01
                            else:
                                fee -= amount * 0.005
                        total = amount + fee
                        if loyalty_discount:
                            total *= 0.95
                        if promo_code:
                            if promo_code == "FIRST":
                                total *= 0.90
                            elif promo_code == "VIP":
                                total *= 0.85
                        return {"status": "approved", "total": round(total, 2), "fee": fee}
                    else:
                        return {"status": "error", "reason": "invalid_cvv"}
                else:
                    return {"status": "error", "reason": "missing_expiry"}
            else:
                return {"status": "error", "reason": "invalid_card"}
        else:
            return {"status": "error", "reason": "invalid_amount"}
    elif payment_type == "paypal":
        fee = amount * 0.034 + 0.40
        return {"status": "approved", "total": round(amount + fee, 2), "fee": fee}
    elif payment_type == "crypto":
        fee = amount * 0.01
        return {"status": "approved", "total": round(amount + fee, 2), "fee": fee}
    else:
        return {"status": "error", "reason": "unsupported_payment"}
