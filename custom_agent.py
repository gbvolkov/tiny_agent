import asyncio
from typing import List

from huggingface_hub import (
    Agent,
    ChatCompletionInputMessage,
    ChatCompletionStreamOutput,
)


async def chat_with_agent(user_prompt: str) -> str:
    async with Agent(
        model="devstral-local",
        base_url="http://127.0.0.1:8080/v1",
        servers=[
            {
                "type": "stdio",
                "command": "npx",
                "args": [
                    "mcp-remote",
                    "http://localhost:7860/gradio_api/mcp/sse",  # Your Gradio MCP server
                ],
            }
        ],
    ) as agent:
        await agent.load_tools()

        collected_chunks: List[str] = []

        async for event in agent.run(user_prompt):
            if isinstance(event, ChatCompletionStreamOutput):
                for choice in event.choices:
                    delta = choice.delta
                    if delta.content:
                        collected_chunks.append(delta.content)
            elif isinstance(event, ChatCompletionInputMessage) and event.role == "tool":
                tool_name = event.name or "tool"
                tool_output = event.content or ""
                print(f"\n[{tool_name}] {tool_output}")

    return "".join(collected_chunks).strip()


def main() -> None:
    prompt = "Hello, world!"
    answer = asyncio.run(chat_with_agent(prompt))
    print(f"\n\nAssistant:\n{answer}")


if __name__ == "__main__":
    main()
