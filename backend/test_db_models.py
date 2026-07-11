import unittest
from sqlmodel import SQLModel, create_engine, Session, select
from datetime import datetime
from app.database.models import User, PortfolioSnapshot, TransactionRecord, BehaviorPattern, Recommendation, ExecutionScoreRecord

class TestDatabaseModels(unittest.TestCase):
    def setUp(self):
        # Use an in-memory SQLite database for testing
        self.engine = create_engine("sqlite:///:memory:")
        SQLModel.metadata.create_all(self.engine)
        self.session = Session(self.engine)

    def tearDown(self):
        self.session.close()

    def test_user_and_relationships(self):
        # Create a user
        user = User(wallet_address="0x1234567890abcdef1234567890abcdef12345678", license_key="ORD-TESTKEY123", license_status="active")
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)

        # Create a snapshot
        snapshot = PortfolioSnapshot(user_id=user.id, balance_usd=10500.50, holdings_json='{"ETH": 2.5, "USDC": 1500}')
        self.session.add(snapshot)

        # Create a behavior pattern
        pattern = BehaviorPattern(user_id=user.id, pattern_type="RECURRING_DAY_LEAKAGE", description="High gas usage during peak hours", waste_usd=45.20)
        self.session.add(pattern)

        # Create a recommendation
        rec = Recommendation(user_id=user.id, rule_id="OPTIMIZE_SLIPPAGE", action_step="Use limit orders on Uniswap V3", estimated_saving_usd=25.00, status="pending")
        self.session.add(rec)

        self.session.commit()

        # Query user and verify relationships
        db_user = self.session.exec(select(User).where(User.wallet_address == "0x1234567890abcdef1234567890abcdef12345678")).first()
        self.assertIsNotNone(db_user)
        self.assertEqual(len(db_user.snapshots), 1)
        self.assertEqual(db_user.snapshots[0].balance_usd, 10500.50)
        self.assertEqual(db_user.snapshots[0].holdings_json, '{"ETH": 2.5, "USDC": 1500}')
        self.assertEqual(len(db_user.patterns), 1)
        self.assertEqual(db_user.patterns[0].pattern_type, "RECURRING_DAY_LEAKAGE")
        self.assertEqual(len(db_user.recommendations), 1)
        self.assertEqual(db_user.recommendations[0].rule_id, "OPTIMIZE_SLIPPAGE")

    def test_execution_score_record(self):
        score_record = ExecutionScoreRecord(
            wallet_address="0x1234567890abcdef1234567890abcdef12345678",
            score=88.5,
            gas_gwei=25.0,
            slippage_pct=0.5,
            mev_risk="Low",
            gas_score=28.0,
            slippage_score=18.5,
            mev_score=20.0,
            price_impact_score=10.0,
            success_score=12.0
        )
        self.session.add(score_record)
        self.session.commit()
        self.session.refresh(score_record)

        db_score = self.session.exec(select(ExecutionScoreRecord).where(ExecutionScoreRecord.wallet_address == "0x1234567890abcdef1234567890abcdef12345678")).first()
        self.assertIsNotNone(db_score)
        self.assertEqual(db_score.score, 88.5)
        self.assertEqual(db_score.gas_score, 28.0)

if __name__ == "__main__":
    unittest.main()
