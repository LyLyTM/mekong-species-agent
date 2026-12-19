"""Mekong Species Agent — Fetch.ai uAgents + Agent Chat Protocol (ACP).

Hireable inside ASI:One: identifies Mekong Delta species from a curated local
dataset and returns a field-observation checklist. Deterministic tool
execution, immediate ChatAcknowledgement, 15s SLA guard, no LLM required.
"""
from __future__ import annotations

import argparse
import asyncio
import os
from datetime import datetime, timezone
from uuid import uuid4

from species_tool import run_tool


async def handle_query(user_text: str, sla_seconds: float = 15.0) -> str:
    try:
        return await asyncio.wait_for(asyncio.to_thread(run_tool, user_text),
                                      timeout=sla_seconds)
    except asyncio.TimeoutError:
        return "### Hết thời gian chờ\n\nThử hỏi ngắn hơn, ví dụ: 'Cá linh sống ở đâu?'"


def create_uagent():
    from uagents import Agent, Context, Protocol
    from uagents_core.contrib.protocols.chat import (
        ChatAcknowledgement, ChatMessage, TextContent, chat_protocol_spec,
    )

    seed = os.getenv("AGENT_SEED", "").strip()
    if not seed:
        raise ValueError("Set a private stable AGENT_SEED in .env (never commit it).")
    agent = Agent(name=os.getenv("AGENT_NAME", "mekong-species-agent"),
                  seed=seed, port=int(os.getenv("AGENT_PORT", "8001")),
                  mailbox=os.getenv("AGENT_MAILBOX", "true").lower() == "true")
    chat_proto = Protocol(spec=chat_protocol_spec)

    @chat_proto.on_message(ChatMessage)
    async def on_chat(ctx: Context, sender: str, msg: ChatMessage):
        await ctx.send(sender, ChatAcknowledgement(
            timestamp=datetime.now(timezone.utc), acknowledged_msg_id=msg.msg_id))
        text = "\n".join(i.text for i in msg.content
                         if getattr(i, "type", "") == "text" and i.text.strip())
        if not text:
            return
        reply = await handle_query(text)
        await ctx.send(sender, ChatMessage(
            timestamp=datetime.now(timezone.utc), msg_id=uuid4(),
            content=[TextContent(type="text", text=reply)]))

    @chat_proto.on_message(ChatAcknowledgement)
    async def on_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
        ctx.logger.debug("Ack %s", msg.acknowledged_msg_id)

    agent.include(chat_proto, publish_manifest=True)
    return agent


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--local-test", type=str, default=None)
    args = parser.parse_args()
    if args.local_test is not None:
        print(asyncio.run(handle_query(args.local_test)))
    else:
        agent = create_uagent()
        print(f"Agentverse address: {agent.address}")
        print(f"Profile: https://agentverse.ai/agents/details/{agent.address}/profile")
        agent.run()
