from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship
from datetime import datetime

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    wallet_address: str = Field(index=True, unique=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # License & Subscription Tracking (Pygmalion Model)
    license_key: Optional[str] = Field(default="ORD-ACTIVE", index=True)
    license_status: str = Field(default="active") # inactive, active, expired
    license_expires_at: Optional[datetime] = None
    
    # Transactional Billing & Micro-payment Credits
    credits_balance_usd: float = Field(default=10.00)
    
    # Relationships
    snapshots: List["PortfolioSnapshot"] = Relationship(back_populates="user")
    patterns: List["BehaviorPattern"] = Relationship(back_populates="user")
    recommendations: List["Recommendation"] = Relationship(back_populates="user")

class PortfolioSnapshot(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    balance_usd: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    holdings_json: str = Field(default="{}")  # JSON representation of token balances
    
    user: User = Relationship(back_populates="snapshots")

class TransactionRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    wallet_address: str = Field(index=True)
    tx_hash: str = Field(unique=True)
    gas_fee_usd: float
    slippage_fee_usd: float
    bridge_fee_usd: float
    timestamp: datetime

class BillingTopupReceipt(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    wallet_address: str = Field(index=True)
    tx_hash: str = Field(unique=True, index=True)
    amount_usd: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class BehaviorPattern(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    pattern_type: str  # e.g., "RECURRING_DAY_LEAKAGE"
    description: str
    waste_usd: float
    last_detected: datetime = Field(default_factory=datetime.utcnow)
    
    user: User = Relationship(back_populates="patterns")

class Recommendation(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    rule_id: str  # e.g., "OPTIMIZE_SLIPPAGE"
    action_step: str
    estimated_saving_usd: float
    status: str = Field(default="pending")  # pending, resolved
    
    user: User = Relationship(back_populates="recommendations")

class ExecutionScoreRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    wallet_address: str = Field(index=True)
    score: float
    gas_gwei: float
    slippage_pct: float
    mev_risk: str
    gas_score: float = Field(default=0.0)
    slippage_score: float = Field(default=0.0)
    mev_score: float = Field(default=0.0)
    price_impact_score: float = Field(default=0.0)
    success_score: float = Field(default=0.0)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
