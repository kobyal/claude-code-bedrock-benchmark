"""
Processor classes for the benchmark codebase.

Contains 8 processor classes with an identical skeleton: process / validate_input
/ transform / persist / log_event / handle_error. The benchmark task is to
refactor these into a single base class.
"""

import logging
from datetime import datetime
from typing import Any, Dict, List, Optional

from models import (
    UserProfile,
    AdminProfile,
    GuestProfile,
    OrderRecord,
    InvoiceRecord,
    PaymentRecord,
    RefundRecord,
    ShipmentRecord,
    ProductItem,
    CategoryItem,
    TagItem,
    ReviewItem,
    NoteItem,
)

from utils import (
    is_valid_email,
    parse_amount,
    format_event,
    days_between,
)


logger = logging.getLogger(__name__)


class UserProcessor:
    """Processes UserProfile records."""

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.config = config or {}
        self.processed_count = 0
        self.error_count = 0
        self.start_time = datetime.utcnow()

    def process(self, items: List[Dict[str, Any]]) -> List[UserProfile]:
        results: List[UserProfile] = []
        for raw in items:
            try:
                if not self.validate_input(raw):
                    self.log_event(raw, "validation_failed")
                    self.error_count += 1
                    continue
                transformed = self.transform(raw)
                self.persist(transformed)
                self.log_event(raw, "processed")
                results.append(transformed)
                self.processed_count += 1
            except Exception as exc:
                self.handle_error(exc, raw)
                self.error_count += 1
        return results

    def validate_input(self, raw: Dict[str, Any]) -> bool:
        if "id" not in raw or "name" not in raw or "email" not in raw:
            return False
        if not is_valid_email(raw["email"]):
            return False
        if not isinstance(raw["id"], int) or raw["id"] < 0:
            return False
        return True

    def transform(self, raw: Dict[str, Any]) -> UserProfile:
        return UserProfile(
            id=raw["id"],
            name=raw["name"].strip(),
            email=raw["email"].lower(),
            role=raw.get("role", "user"),
        )

    def persist(self, obj: UserProfile) -> None:
        logger.debug("persisting user %s", obj.id)
        # In real life this would hit a database. Mocked for the benchmark.

    def log_event(self, raw: Dict[str, Any], action: str) -> None:
        event = format_event(self.__class__.__name__, raw.get("id"), action)
        logger.info(event)

    def handle_error(self, exc: Exception, raw: Dict[str, Any]) -> None:
        logger.error("UserProcessor failed on %s: %s", raw.get("id"), exc)

    def stats(self) -> Dict[str, Any]:
        return {
            "processed": self.processed_count,
            "errors": self.error_count,
            "elapsed": days_between(self.start_time, datetime.utcnow()),
        }


class OrderProcessor:
    """Processes OrderRecord records."""

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.config = config or {}
        self.processed_count = 0
        self.error_count = 0
        self.start_time = datetime.utcnow()

    def process(self, items: List[Dict[str, Any]]) -> List[OrderRecord]:
        results: List[OrderRecord] = []
        for raw in items:
            try:
                if not self.validate_input(raw):
                    self.log_event(raw, "validation_failed")
                    self.error_count += 1
                    continue
                transformed = self.transform(raw)
                self.persist(transformed)
                self.log_event(raw, "processed")
                results.append(transformed)
                self.processed_count += 1
            except Exception as exc:
                self.handle_error(exc, raw)
                self.error_count += 1
        return results

    def validate_input(self, raw: Dict[str, Any]) -> bool:
        if "id" not in raw or "name" not in raw or "amount" not in raw:
            return False
        try:
            amt = parse_amount(raw["amount"])
        except Exception:
            return False
        if amt < 0:
            return False
        if not isinstance(raw["id"], int) or raw["id"] < 0:
            return False
        return True

    def transform(self, raw: Dict[str, Any]) -> OrderRecord:
        return OrderRecord(
            id=raw["id"],
            name=raw["name"].strip(),
            amount=parse_amount(raw["amount"]),
            status=raw.get("status", "pending"),
            customer_id=raw.get("customer_id"),
        )

    def persist(self, obj: OrderRecord) -> None:
        logger.debug("persisting order %s", obj.id)

    def log_event(self, raw: Dict[str, Any], action: str) -> None:
        event = format_event(self.__class__.__name__, raw.get("id"), action)
        logger.info(event)

    def handle_error(self, exc: Exception, raw: Dict[str, Any]) -> None:
        logger.error("OrderProcessor failed on %s: %s", raw.get("id"), exc)

    def stats(self) -> Dict[str, Any]:
        return {
            "processed": self.processed_count,
            "errors": self.error_count,
            "elapsed": days_between(self.start_time, datetime.utcnow()),
        }


class ProductProcessor:
    """Processes ProductItem records."""

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.config = config or {}
        self.processed_count = 0
        self.error_count = 0
        self.start_time = datetime.utcnow()

    def process(self, items: List[Dict[str, Any]]) -> List[ProductItem]:
        results: List[ProductItem] = []
        for raw in items:
            try:
                if not self.validate_input(raw):
                    self.log_event(raw, "validation_failed")
                    self.error_count += 1
                    continue
                transformed = self.transform(raw)
                self.persist(transformed)
                self.log_event(raw, "processed")
                results.append(transformed)
                self.processed_count += 1
            except Exception as exc:
                self.handle_error(exc, raw)
                self.error_count += 1
        return results

    def validate_input(self, raw: Dict[str, Any]) -> bool:
        if "id" not in raw or "name" not in raw:
            return False
        if "price" in raw:
            try:
                if parse_amount(raw["price"]) < 0:
                    return False
            except Exception:
                return False
        if not isinstance(raw["id"], int) or raw["id"] < 0:
            return False
        return True

    def transform(self, raw: Dict[str, Any]) -> ProductItem:
        return ProductItem(
            id=raw["id"],
            name=raw["name"].strip(),
            description=raw.get("description", ""),
            price=parse_amount(raw.get("price", 0)),
            stock=int(raw.get("stock", 0)),
        )

    def persist(self, obj: ProductItem) -> None:
        logger.debug("persisting product %s", obj.id)

    def log_event(self, raw: Dict[str, Any], action: str) -> None:
        event = format_event(self.__class__.__name__, raw.get("id"), action)
        logger.info(event)

    def handle_error(self, exc: Exception, raw: Dict[str, Any]) -> None:
        logger.error("ProductProcessor failed on %s: %s", raw.get("id"), exc)

    def stats(self) -> Dict[str, Any]:
        return {
            "processed": self.processed_count,
            "errors": self.error_count,
            "elapsed": days_between(self.start_time, datetime.utcnow()),
        }


class PaymentProcessor:
    """Processes PaymentRecord records."""

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.config = config or {}
        self.processed_count = 0
        self.error_count = 0
        self.start_time = datetime.utcnow()

    def process(self, items: List[Dict[str, Any]]) -> List[PaymentRecord]:
        results: List[PaymentRecord] = []
        for raw in items:
            try:
                if not self.validate_input(raw):
                    self.log_event(raw, "validation_failed")
                    self.error_count += 1
                    continue
                transformed = self.transform(raw)
                self.persist(transformed)
                self.log_event(raw, "processed")
                results.append(transformed)
                self.processed_count += 1
            except Exception as exc:
                self.handle_error(exc, raw)
                self.error_count += 1
        return results

    def validate_input(self, raw: Dict[str, Any]) -> bool:
        if "id" not in raw or "amount" not in raw or "method" not in raw:
            return False
        try:
            amt = parse_amount(raw["amount"])
        except Exception:
            return False
        if amt < 0:
            return False
        return True

    def transform(self, raw: Dict[str, Any]) -> PaymentRecord:
        return PaymentRecord(
            id=raw["id"],
            name=raw.get("name", f"payment-{raw['id']}"),
            amount=parse_amount(raw["amount"]),
            method=raw["method"],
            customer_id=raw.get("customer_id"),
        )

    def persist(self, obj: PaymentRecord) -> None:
        logger.debug("persisting payment %s", obj.id)

    def log_event(self, raw: Dict[str, Any], action: str) -> None:
        event = format_event(self.__class__.__name__, raw.get("id"), action)
        logger.info(event)

    def handle_error(self, exc: Exception, raw: Dict[str, Any]) -> None:
        logger.error("PaymentProcessor failed on %s: %s", raw.get("id"), exc)

    def stats(self) -> Dict[str, Any]:
        return {
            "processed": self.processed_count,
            "errors": self.error_count,
            "elapsed": days_between(self.start_time, datetime.utcnow()),
        }


class InvoiceProcessor:
    """Processes InvoiceRecord records."""

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.config = config or {}
        self.processed_count = 0
        self.error_count = 0
        self.start_time = datetime.utcnow()

    def process(self, items: List[Dict[str, Any]]) -> List[InvoiceRecord]:
        results: List[InvoiceRecord] = []
        for raw in items:
            try:
                if not self.validate_input(raw):
                    self.log_event(raw, "validation_failed")
                    self.error_count += 1
                    continue
                transformed = self.transform(raw)
                self.persist(transformed)
                self.log_event(raw, "processed")
                results.append(transformed)
                self.processed_count += 1
            except Exception as exc:
                self.handle_error(exc, raw)
                self.error_count += 1
        return results

    def validate_input(self, raw: Dict[str, Any]) -> bool:
        if "id" not in raw or "name" not in raw or "amount" not in raw:
            return False
        try:
            amt = parse_amount(raw["amount"])
        except Exception:
            return False
        if amt < 0:
            return False
        return True

    def transform(self, raw: Dict[str, Any]) -> InvoiceRecord:
        return InvoiceRecord(
            id=raw["id"],
            name=raw["name"].strip(),
            amount=parse_amount(raw["amount"]),
            customer_id=raw.get("customer_id"),
        )

    def persist(self, obj: InvoiceRecord) -> None:
        logger.debug("persisting invoice %s", obj.id)

    def log_event(self, raw: Dict[str, Any], action: str) -> None:
        event = format_event(self.__class__.__name__, raw.get("id"), action)
        logger.info(event)

    def handle_error(self, exc: Exception, raw: Dict[str, Any]) -> None:
        logger.error("InvoiceProcessor failed on %s: %s", raw.get("id"), exc)

    def stats(self) -> Dict[str, Any]:
        return {
            "processed": self.processed_count,
            "errors": self.error_count,
            "elapsed": days_between(self.start_time, datetime.utcnow()),
        }


class ShipmentProcessor:
    """Processes ShipmentRecord records."""

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.config = config or {}
        self.processed_count = 0
        self.error_count = 0
        self.start_time = datetime.utcnow()

    def process(self, items: List[Dict[str, Any]]) -> List[ShipmentRecord]:
        results: List[ShipmentRecord] = []
        for raw in items:
            try:
                if not self.validate_input(raw):
                    self.log_event(raw, "validation_failed")
                    self.error_count += 1
                    continue
                transformed = self.transform(raw)
                self.persist(transformed)
                self.log_event(raw, "processed")
                results.append(transformed)
                self.processed_count += 1
            except Exception as exc:
                self.handle_error(exc, raw)
                self.error_count += 1
        return results

    def validate_input(self, raw: Dict[str, Any]) -> bool:
        if "id" not in raw or "name" not in raw:
            return False
        if "amount" in raw:
            try:
                if parse_amount(raw["amount"]) < 0:
                    return False
            except Exception:
                return False
        return True

    def transform(self, raw: Dict[str, Any]) -> ShipmentRecord:
        return ShipmentRecord(
            id=raw["id"],
            name=raw["name"].strip(),
            amount=parse_amount(raw.get("amount", 0)),
            carrier=raw.get("carrier", "unknown"),
            customer_id=raw.get("customer_id"),
        )

    def persist(self, obj: ShipmentRecord) -> None:
        logger.debug("persisting shipment %s", obj.id)

    def log_event(self, raw: Dict[str, Any], action: str) -> None:
        event = format_event(self.__class__.__name__, raw.get("id"), action)
        logger.info(event)

    def handle_error(self, exc: Exception, raw: Dict[str, Any]) -> None:
        logger.error("ShipmentProcessor failed on %s: %s", raw.get("id"), exc)

    def stats(self) -> Dict[str, Any]:
        return {
            "processed": self.processed_count,
            "errors": self.error_count,
            "elapsed": days_between(self.start_time, datetime.utcnow()),
        }


class ReviewProcessor:
    """Processes ReviewItem records."""

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.config = config or {}
        self.processed_count = 0
        self.error_count = 0
        self.start_time = datetime.utcnow()

    def process(self, items: List[Dict[str, Any]]) -> List[ReviewItem]:
        results: List[ReviewItem] = []
        for raw in items:
            try:
                if not self.validate_input(raw):
                    self.log_event(raw, "validation_failed")
                    self.error_count += 1
                    continue
                transformed = self.transform(raw)
                self.persist(transformed)
                self.log_event(raw, "processed")
                results.append(transformed)
                self.processed_count += 1
            except Exception as exc:
                self.handle_error(exc, raw)
                self.error_count += 1
        return results

    def validate_input(self, raw: Dict[str, Any]) -> bool:
        if "id" not in raw or "name" not in raw:
            return False
        rating = raw.get("rating", 0)
        if not isinstance(rating, int) or rating < 0 or rating > 5:
            return False
        return True

    def transform(self, raw: Dict[str, Any]) -> ReviewItem:
        return ReviewItem(
            id=raw["id"],
            name=raw["name"].strip(),
            content=raw.get("content", ""),
            rating=raw.get("rating", 0),
            author_id=raw.get("author_id"),
        )

    def persist(self, obj: ReviewItem) -> None:
        logger.debug("persisting review %s", obj.id)

    def log_event(self, raw: Dict[str, Any], action: str) -> None:
        event = format_event(self.__class__.__name__, raw.get("id"), action)
        logger.info(event)

    def handle_error(self, exc: Exception, raw: Dict[str, Any]) -> None:
        logger.error("ReviewProcessor failed on %s: %s", raw.get("id"), exc)

    def stats(self) -> Dict[str, Any]:
        return {
            "processed": self.processed_count,
            "errors": self.error_count,
            "elapsed": days_between(self.start_time, datetime.utcnow()),
        }


class NotificationProcessor:
    """Processes notification events.

    Wraps either NoteItem or general notification payloads. Same pipeline shape
    as the other processors — used here to demonstrate that even when the
    transform target differs slightly the surrounding boilerplate is identical.
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        self.config = config or {}
        self.processed_count = 0
        self.error_count = 0
        self.start_time = datetime.utcnow()

    def process(self, items: List[Dict[str, Any]]) -> List[NoteItem]:
        results: List[NoteItem] = []
        for raw in items:
            try:
                if not self.validate_input(raw):
                    self.log_event(raw, "validation_failed")
                    self.error_count += 1
                    continue
                transformed = self.transform(raw)
                self.persist(transformed)
                self.log_event(raw, "processed")
                results.append(transformed)
                self.processed_count += 1
            except Exception as exc:
                self.handle_error(exc, raw)
                self.error_count += 1
        return results

    def validate_input(self, raw: Dict[str, Any]) -> bool:
        if "id" not in raw or "name" not in raw:
            return False
        if not isinstance(raw["id"], int) or raw["id"] < 0:
            return False
        return True

    def transform(self, raw: Dict[str, Any]) -> NoteItem:
        return NoteItem(
            id=raw["id"],
            name=raw["name"].strip(),
            content=raw.get("content", ""),
            pinned=raw.get("pinned", False),
            author_id=raw.get("author_id"),
        )

    def persist(self, obj: NoteItem) -> None:
        logger.debug("persisting note %s", obj.id)

    def log_event(self, raw: Dict[str, Any], action: str) -> None:
        event = format_event(self.__class__.__name__, raw.get("id"), action)
        logger.info(event)

    def handle_error(self, exc: Exception, raw: Dict[str, Any]) -> None:
        logger.error("NotificationProcessor failed on %s: %s", raw.get("id"), exc)

    def stats(self) -> Dict[str, Any]:
        return {
            "processed": self.processed_count,
            "errors": self.error_count,
            "elapsed": days_between(self.start_time, datetime.utcnow()),
        }
