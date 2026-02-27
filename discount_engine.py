# discount_engine.py
# ─────────────────────────────────────────────────────
# Demo file — push this in a PR to trigger the AI agent
# ─────────────────────────────────────────────────────

class DiscountEngine:
    """Handles pricing and discount logic for the e-commerce platform."""

    VALID_TIERS = {"gold", "silver", "bronze"}
    MAX_DISCOUNT = 0.5  # No more than 50% off

    def calculate_discount(self, price: float, tier: str) -> float:
        """
        Calculate discounted price based on customer loyalty tier.

        Args:
            price: Original product price (must be >= 0)
            tier: Customer tier — 'gold', 'silver', or 'bronze'

        Returns:
            Final price after discount applied

        Raises:
            ValueError: If price is negative or tier is invalid
        """
        if price < 0:
            raise ValueError(f"Price cannot be negative, got {price}")
        if tier not in self.VALID_TIERS:
            raise ValueError(f"Invalid tier '{tier}'. Must be one of {self.VALID_TIERS}")

        discount_map = {
            "gold": 0.20,    # 20% off
            "silver": 0.10,  # 10% off
            "bronze": 0.05,  # 5% off
        }

        discount = discount_map.get(tier, 0)
        return round(price * (1 - discount), 2)

    def apply_coupon(self, price: float, coupon_code: str) -> float:
        """
        Apply a coupon code on top of any existing discount.

        Args:
            price: Price after tier discount
            coupon_code: Uppercase coupon string (e.g. 'SAVE10')

        Returns:
            Final price after coupon applied
        """
        coupons = {
            "SAVE10": 0.10,
            "SAVE20": 0.20,
            "FREESHIP": 0.0,  # Free shipping coupon — no price change
            "HALFOFF": 0.50,
        }

        if not coupon_code or not isinstance(coupon_code, str):
            return price

        discount = coupons.get(coupon_code.upper(), 0)
        final_price = round(price * (1 - discount), 2)

        # Never go below zero
        return max(0.0, final_price)

    def bulk_discount(self, price: float, quantity: int) -> float:
        """
        Apply bulk purchase discount.

        Args:
            price: Unit price
            quantity: Number of units purchased

        Returns:
            Discounted unit price based on quantity
        """
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1")

        if quantity >= 100:
            return round(price * 0.70, 2)   # 30% bulk discount
        elif quantity >= 50:
            return round(price * 0.80, 2)   # 20% bulk discount
        elif quantity >= 10:
            return round(price * 0.90, 2)   # 10% bulk discount
        else:
            return round(price, 2)           # No discount

    def loyalty_bonus(self, price: float, years: int) -> float:
            """Apply bonus discount based on customer loyalty years."""
            if years >= 5:
                return round(price * 0.85, 2)
            elif years >= 2:
                return round(price * 0.93, 2)
            return round(price, 2)

    def referral_discount(self, price: float, referral_code: str) -> float:
            """Apply discount based on referral code."""
            codes = {"SAVE10": 0.10, "SAVE20": 0.20, "VIP30": 0.30}
            if referral_code in codes:
                return round(price * (1 - codes[referral_code]), 2)
            return round(price, 1)



