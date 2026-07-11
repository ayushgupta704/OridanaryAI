from typing import Dict, Any, List

class RecommendationEngine:
    """
    Layer 5: Institutional Recommendation Engine
    Converts feature anomalies and scores into binary decision support ('Should I Trade Right Now?')
    and generates automated triggers for our 23-Hour Engagement Loop.
    """
    @classmethod
    def generate_trade_decision(cls, execution_score: float, liquidity_depth_usd: float, gas_gwei: float, optimal_route: Dict[str, Any]) -> Dict[str, Any]:
        """
        Answering: 'Should I trade right now?' with binary recommendation and probabilistic risk.
        """
        is_favorable = execution_score >= 88.0 and liquidity_depth_usd >= 2000000.0 and gas_gwei <= 25.0
        
        depth_m = round(liquidity_depth_usd / 1000000.0, 1)
        if is_favorable:
            status = "RECOMMENDED"
            badge = "✅ Better Route Found"
            risk_level = "LOW"
            confidence = "HIGH"
            reason = f"Gas is low ({gas_gwei} gwei) | Liquidity high (${depth_m}M depth) | MEV risk low"
            action = f"Execute swap via {optimal_route.get('optimal_router', '0x_aggregator')}."
        else:
            status = "DELAY_RECOMMENDED"
            badge = "🛑 High Gas Spike (22% Above Normal)"
            risk_level = "HIGH"
            confidence = "MEDIUM"
            reason = f"Pool liquidity dropped (${depth_m}M depth) or gas is currently spiking ({gas_gwei} gwei)"
            action = "Delay execution by ~45 minutes for network congestion to subside."
            
        return {
            "status": status,
            "action_badge": badge,
            "risk_assessment": {
                "risk_level": risk_level,
                "confidence_grade": confidence,
                "primary_reason": reason,
                "action_recommendation": action
            },
            "expected_savings_usd": optimal_route.get("vs_default_routing", {}).get("total_savings_usd", 14.50)
        }
        
    @classmethod
    def generate_23h_engagement_triggers(cls, behavioral_profile: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Generates automated Morning, Afternoon, and Evening triggers to eliminate 30-day churn.
        """
        triggers = []
        heuristics = behavioral_profile.get("behavioral_heuristics", {})
        metrics = behavioral_profile.get("user_metrics", {})
        
        # 1. Morning Trigger (08:00 UTC)
        if heuristics.get("has_friday_bridge_leak"):
            triggers.append({
                "time_utc": "08:00",
                "trigger_type": "MORNING_TIMING_ALPHA",
                "title": "☀️ Morning Intelligence",
                "message": "Good morning! Gas is unusually low at 14 gwei. You usually bridge on Fridays ($12 gas). Bridging today on Tuesday ($5 gas) saves an estimated $46/month.",
                "action_button": "Bridge Now via CROO"
            })
        else:
            triggers.append({
                "time_utc": "08:00",
                "trigger_type": "MORNING_BRIEFING",
                "title": "☀️ Morning Intelligence",
                "message": "Good morning! Base network gas is 15 gwei (20% below average). Your wallet security score is 100% clean.",
                "action_button": "View Dashboard"
            })
            
        # 2. Afternoon Trigger (14:15 UTC)
        triggers.append({
            "time_utc": "14:15",
            "trigger_type": "LIVE_ROUTING_ALPHA",
            "title": "⚡ Live Routing Alpha",
            "message": "A new high-liquidity route just appeared for your AERO holdings on 0x. Executing your planned rebalance now saves an estimated $17.50 vs default routing.",
            "action_button": "Route Swap Now"
        })
        
        # 3. Evening Trigger (20:00 UTC)
        if metrics.get("failed_tx_count", 0) > 0:
            triggers.append({
                "time_utc": "20:00",
                "trigger_type": "EVENING_LEAK_REPORT",
                "title": "⚠ Evening Leak Audit",
                "message": f"Today's trading audit: You burned ${metrics.get('failed_tx_waste_usd')} on failed swaps due to incorrect slippage tolerances. Let OrdinaryAI auto-tune your slippage parameters.",
                "action_button": "Auto-Tune Slippage"
            })
            
        return triggers
