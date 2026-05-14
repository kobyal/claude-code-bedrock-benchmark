"""
Data models for the benchmark codebase.

Contains 15 dataclasses with significant duplication — each model carries the
same lifecycle fields and validate / to_dict / from_dict / equality boilerplate.
The benchmark task is to refactor these into a base class hierarchy.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, Dict, Any, List


# ---------------------------------------------------------------------------
# Profile models
# ---------------------------------------------------------------------------

@dataclass
class UserProfile:
    id: int
    name: str
    email: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    role: str = "user"
    last_login: Optional[datetime] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if "@" not in self.email:
            errors.append("email must contain @")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "role": self.role,
            "last_login": self.last_login.isoformat() if self.last_login else None,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "UserProfile":
        return cls(
            id=data["id"],
            name=data["name"],
            email=data["email"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            role=data.get("role", "user"),
            last_login=datetime.fromisoformat(data["last_login"]) if data.get("last_login") else None,
        )

    def __repr__(self) -> str:
        return f"UserProfile(id={self.id}, name={self.name!r}, email={self.email!r}, role={self.role!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, UserProfile) and self.id == other.id


@dataclass
class AdminProfile:
    id: int
    name: str
    email: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    permissions: List[str] = field(default_factory=list)
    last_login: Optional[datetime] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if "@" not in self.email:
            errors.append("email must contain @")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "permissions": self.permissions,
            "last_login": self.last_login.isoformat() if self.last_login else None,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AdminProfile":
        return cls(
            id=data["id"],
            name=data["name"],
            email=data["email"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            permissions=data.get("permissions", []),
            last_login=datetime.fromisoformat(data["last_login"]) if data.get("last_login") else None,
        )

    def __repr__(self) -> str:
        return f"AdminProfile(id={self.id}, name={self.name!r}, email={self.email!r}, permissions={self.permissions!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, AdminProfile) and self.id == other.id


@dataclass
class GuestProfile:
    id: int
    name: str
    email: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    session_token: Optional[str] = None
    last_login: Optional[datetime] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if "@" not in self.email:
            errors.append("email must contain @")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "session_token": self.session_token,
            "last_login": self.last_login.isoformat() if self.last_login else None,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "GuestProfile":
        return cls(
            id=data["id"],
            name=data["name"],
            email=data["email"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            session_token=data.get("session_token"),
            last_login=datetime.fromisoformat(data["last_login"]) if data.get("last_login") else None,
        )

    def __repr__(self) -> str:
        return f"GuestProfile(id={self.id}, name={self.name!r}, email={self.email!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, GuestProfile) and self.id == other.id


@dataclass
class ManagerProfile:
    id: int
    name: str
    email: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    department: str = "general"
    last_login: Optional[datetime] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if "@" not in self.email:
            errors.append("email must contain @")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "department": self.department,
            "last_login": self.last_login.isoformat() if self.last_login else None,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ManagerProfile":
        return cls(
            id=data["id"],
            name=data["name"],
            email=data["email"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            department=data.get("department", "general"),
            last_login=datetime.fromisoformat(data["last_login"]) if data.get("last_login") else None,
        )

    def __repr__(self) -> str:
        return f"ManagerProfile(id={self.id}, name={self.name!r}, dept={self.department!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, ManagerProfile) and self.id == other.id


@dataclass
class EmployeeProfile:
    id: int
    name: str
    email: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    title: str = "engineer"
    last_login: Optional[datetime] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if "@" not in self.email:
            errors.append("email must contain @")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "title": self.title,
            "last_login": self.last_login.isoformat() if self.last_login else None,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EmployeeProfile":
        return cls(
            id=data["id"],
            name=data["name"],
            email=data["email"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            title=data.get("title", "engineer"),
            last_login=datetime.fromisoformat(data["last_login"]) if data.get("last_login") else None,
        )

    def __repr__(self) -> str:
        return f"EmployeeProfile(id={self.id}, name={self.name!r}, title={self.title!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, EmployeeProfile) and self.id == other.id


# ---------------------------------------------------------------------------
# Transactional records
# ---------------------------------------------------------------------------

@dataclass
class OrderRecord:
    id: int
    name: str
    amount: float
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    status: str = "pending"
    customer_id: Optional[int] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.amount < 0:
            errors.append("amount must be non-negative")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "amount": self.amount,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "status": self.status,
            "customer_id": self.customer_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "OrderRecord":
        return cls(
            id=data["id"],
            name=data["name"],
            amount=data["amount"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            status=data.get("status", "pending"),
            customer_id=data.get("customer_id"),
        )

    def __repr__(self) -> str:
        return f"OrderRecord(id={self.id}, name={self.name!r}, amount={self.amount}, status={self.status!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, OrderRecord) and self.id == other.id


@dataclass
class InvoiceRecord:
    id: int
    name: str
    amount: float
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    due_date: Optional[datetime] = None
    customer_id: Optional[int] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.amount < 0:
            errors.append("amount must be non-negative")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "amount": self.amount,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "customer_id": self.customer_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "InvoiceRecord":
        return cls(
            id=data["id"],
            name=data["name"],
            amount=data["amount"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            due_date=datetime.fromisoformat(data["due_date"]) if data.get("due_date") else None,
            customer_id=data.get("customer_id"),
        )

    def __repr__(self) -> str:
        return f"InvoiceRecord(id={self.id}, name={self.name!r}, amount={self.amount})"

    def __eq__(self, other) -> bool:
        return isinstance(other, InvoiceRecord) and self.id == other.id


@dataclass
class PaymentRecord:
    id: int
    name: str
    amount: float
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    method: str = "card"
    customer_id: Optional[int] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.amount < 0:
            errors.append("amount must be non-negative")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "amount": self.amount,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "method": self.method,
            "customer_id": self.customer_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PaymentRecord":
        return cls(
            id=data["id"],
            name=data["name"],
            amount=data["amount"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            method=data.get("method", "card"),
            customer_id=data.get("customer_id"),
        )

    def __repr__(self) -> str:
        return f"PaymentRecord(id={self.id}, amount={self.amount}, method={self.method!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, PaymentRecord) and self.id == other.id


@dataclass
class RefundRecord:
    id: int
    name: str
    amount: float
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    reason: str = ""
    customer_id: Optional[int] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.amount < 0:
            errors.append("amount must be non-negative")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "amount": self.amount,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "reason": self.reason,
            "customer_id": self.customer_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "RefundRecord":
        return cls(
            id=data["id"],
            name=data["name"],
            amount=data["amount"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            reason=data.get("reason", ""),
            customer_id=data.get("customer_id"),
        )

    def __repr__(self) -> str:
        return f"RefundRecord(id={self.id}, amount={self.amount}, reason={self.reason!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, RefundRecord) and self.id == other.id


@dataclass
class ShipmentRecord:
    id: int
    name: str
    amount: float
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    carrier: str = "unknown"
    customer_id: Optional[int] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.amount < 0:
            errors.append("amount must be non-negative")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "amount": self.amount,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "carrier": self.carrier,
            "customer_id": self.customer_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ShipmentRecord":
        return cls(
            id=data["id"],
            name=data["name"],
            amount=data["amount"],
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            carrier=data.get("carrier", "unknown"),
            customer_id=data.get("customer_id"),
        )

    def __repr__(self) -> str:
        return f"ShipmentRecord(id={self.id}, carrier={self.carrier!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, ShipmentRecord) and self.id == other.id


# ---------------------------------------------------------------------------
# Catalog items
# ---------------------------------------------------------------------------

@dataclass
class ProductItem:
    id: int
    name: str
    description: str = ""
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    price: float = 0.0
    stock: int = 0

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.price < 0:
            errors.append("price must be non-negative")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "price": self.price,
            "stock": self.stock,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ProductItem":
        return cls(
            id=data["id"],
            name=data["name"],
            description=data.get("description", ""),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            price=data.get("price", 0.0),
            stock=data.get("stock", 0),
        )

    def __repr__(self) -> str:
        return f"ProductItem(id={self.id}, name={self.name!r}, price={self.price}, stock={self.stock})"

    def __eq__(self, other) -> bool:
        return isinstance(other, ProductItem) and self.id == other.id


@dataclass
class CategoryItem:
    id: int
    name: str
    description: str = ""
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    parent_id: Optional[int] = None
    sort_order: int = 0

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "parent_id": self.parent_id,
            "sort_order": self.sort_order,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CategoryItem":
        return cls(
            id=data["id"],
            name=data["name"],
            description=data.get("description", ""),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            parent_id=data.get("parent_id"),
            sort_order=data.get("sort_order", 0),
        )

    def __repr__(self) -> str:
        return f"CategoryItem(id={self.id}, name={self.name!r}, parent={self.parent_id})"

    def __eq__(self, other) -> bool:
        return isinstance(other, CategoryItem) and self.id == other.id


@dataclass
class TagItem:
    id: int
    name: str
    description: str = ""
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    color: str = "#888888"
    usage_count: int = 0

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "color": self.color,
            "usage_count": self.usage_count,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TagItem":
        return cls(
            id=data["id"],
            name=data["name"],
            description=data.get("description", ""),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            color=data.get("color", "#888888"),
            usage_count=data.get("usage_count", 0),
        )

    def __repr__(self) -> str:
        return f"TagItem(id={self.id}, name={self.name!r}, color={self.color!r})"

    def __eq__(self, other) -> bool:
        return isinstance(other, TagItem) and self.id == other.id


@dataclass
class ReviewItem:
    id: int
    name: str
    content: str = ""
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    rating: int = 0
    author_id: Optional[int] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.rating < 0 or self.rating > 5:
            errors.append("rating must be between 0 and 5")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "content": self.content,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "rating": self.rating,
            "author_id": self.author_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ReviewItem":
        return cls(
            id=data["id"],
            name=data["name"],
            content=data.get("content", ""),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            rating=data.get("rating", 0),
            author_id=data.get("author_id"),
        )

    def __repr__(self) -> str:
        return f"ReviewItem(id={self.id}, rating={self.rating})"

    def __eq__(self, other) -> bool:
        return isinstance(other, ReviewItem) and self.id == other.id


@dataclass
class NoteItem:
    id: int
    name: str
    content: str = ""
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    is_active: bool = True
    pinned: bool = False
    author_id: Optional[int] = None

    def validate(self) -> List[str]:
        errors = []
        if not self.name or not self.name.strip():
            errors.append("name is required")
        if self.id < 0:
            errors.append("id must be non-negative")
        return errors

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "content": self.content,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
            "pinned": self.pinned,
            "author_id": self.author_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "NoteItem":
        return cls(
            id=data["id"],
            name=data["name"],
            content=data.get("content", ""),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.utcnow(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.utcnow(),
            is_active=data.get("is_active", True),
            pinned=data.get("pinned", False),
            author_id=data.get("author_id"),
        )

    def __repr__(self) -> str:
        return f"NoteItem(id={self.id}, pinned={self.pinned})"

    def __eq__(self, other) -> bool:
        return isinstance(other, NoteItem) and self.id == other.id
