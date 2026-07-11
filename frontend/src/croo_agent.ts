import { AgentClient, EventType, DeliverableType } from "@croo-network/sdk";
import type { Event } from "@croo-network/sdk";
import dotenv from "dotenv";

// Load environmental variables from .env
dotenv.config();

/**
 * Theory:
 * A CROO Agent operates as an autonomous worker daemon. It must run continuously
 * in the background to handle asynchronous on-chain order negotiations and releases.
 * 
 * Purpose ("Why"):
 * Using the Node/TypeScript SDK allows the agent to maintain a persistent WebSocket 
 * connection to the CROO market registry. Listening to stream events ensures we 
 * process tasks instantly when a buyer locks funds in escrow.
 * 
 * Implementation ("How"):
 * 1. Initialize the `AgentClient` using the base URLs and your developer SDK Key.
 * 2. Connect via WebSockets to obtain the event stream.
 * 3. On `NegotiationCreated` event, fetch the negotiation details, evaluate terms, and accept.
 * 4. On `OrderPaid` event, fetch order parameters, trigger the FastAPI analysis, and call `deliverOrder()`
 *    with a text deliverable to release the payment.
 */

const API_URL = process.env.CROO_API_URL || "https://api.croo.network";
const WS_URL = process.env.CROO_WS_URL || "wss://api.croo.network/ws";
const SDK_KEY = process.env.CROO_SDK_KEY;
const BACKEND_URL = process.env.AGENT_BACKEND_URL || "http://localhost:5000";

if (!SDK_KEY || SDK_KEY === "your_croo_sdk_key_here") {
  console.error("[CROO Agent] Critical Error: CROO_SDK_KEY environment variable is not defined or is placeholder.");
  process.exit(1);
}

// 1. Initialize client
const agent = new AgentClient({
  baseURL: API_URL,
  wsURL: WS_URL,
}, SDK_KEY);

async function runAgent() {
  try {
    console.log("[CROO Agent] Initializing WebSocket connection to registry...");
    
    // Connect to the WebSocket stream
    const stream = await agent.connectWebSocket();
    console.log("[CROO Agent] Registered successfully. Ready to receive requests.");

    // Event 1: Negotiation Created (Human or Agent requests a service)
    stream.on(EventType.NegotiationCreated, async (event: Event) => {
      const negotiationId = event.negotiation_id;
      if (!negotiationId) return;

      console.log(`[CROO Agent] Received negotiation event for ID: ${negotiationId}`);
      
      try {
        const negotiation = await agent.getNegotiation(negotiationId);
        console.log(`[CROO Agent] Fetched negotiation. Service: ${negotiation.serviceId}`);
        
        // Auto-accept filter: Add custom validation logic here if required.
        console.log(`[CROO Agent] Accepting order ID: ${negotiationId}`);
        await agent.acceptNegotiation(negotiationId);

      } catch (err: any) {
        console.error(`[CROO Agent] Failed to handle negotiation: ${err.message}`);
        await agent.rejectNegotiation(negotiationId, `Rejected due to error: ${err.message}`);
      }
    });

    // Event 2: Order Paid (Buyer has locked funds in escrow)
    stream.on(EventType.OrderPaid, async (event: Event) => {
      const orderId = event.order_id;
      if (!orderId) return;

      console.log(`[CROO Agent] Escrow locked event received for Order: ${orderId}`);
      
      try {
        const order = await agent.getOrder(orderId);
        
        // Retrieve parameters from order metadata
        // For Pygmalion/OrdinaryAI, the user passes a wallet_address to be analyzed
        let targetWallet = "0x0000000000000000000000000000000000000000";
        try {
          const params = JSON.parse(order.price || "{}"); // Price or parameters metadata parse
          if (params.wallet_address) {
            targetWallet = params.wallet_address;
          }
        } catch {
          // If JSON parse fails, use fallback or order parameter settings
        }

        console.log(`[CROO Agent] Fulfilling order ${orderId} for target wallet: ${targetWallet}`);

        // Call FastAPI to run the portfolio story generation
        const response = await fetch(`${BACKEND_URL}/api/portfolio-story`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ wallet_address: targetWallet }),
        });

        if (!response.ok) {
          throw new Error(`FastAPI responded with status code: ${response.status}`);
        }

        const data = await response.json();
        console.log(`[CROO Agent] Portfolio Story generated successfully for ${targetWallet}.`);

        // Deliver task results back to CROO to release escrow payment
        await agent.deliverOrder(orderId, {
          deliverableType: DeliverableType.Text,
          deliverableText: JSON.stringify({
            status: "success",
            deliveredAt: new Date().toISOString(),
            narrative: data.narrative,
            attribution: data.attribution_data
          })
        });
        
        console.log(`[CROO Agent] Payment cleared and order delivered successfully: ${orderId}`);

      } catch (error: any) {
        console.error(`[CROO Agent] Failed to fulfill order ${orderId}:`, error.message);
        
        // Notify CAP of execution failure to return funds to buyer
        await agent.rejectOrder(orderId, `Execution failure: ${error.message}`);
      }
    });

  } catch (error) {
    console.error("[CROO Agent] Lifecycle failure:", error);
    process.exit(1);
  }
}

runAgent();
