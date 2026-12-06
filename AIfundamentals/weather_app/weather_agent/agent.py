import json
from .tools import TOOL_FUNCTION_MAPPING
from .prompts import build_system_prompt
from .config import MAX_TURNAROUNDS, MAX_TOKENS
from .client import get_client
from .tools.schema import TOOL_MENU


def run_agent_turn(messages: list[dict], max_turns: int = MAX_TURNAROUNDS) -> str:
    client, model, _provider = get_client()
    working_list = [
        {
            "role": "system",
            "content": build_system_prompt()
        },
        *messages
    ]
    for _ in range(max_turns):
        # Send the conversation to the model and get its response.
        response = client.chat.completions.create(
            model=model,
            messages=working_list,
            tools=TOOL_MENU,
            max_tokens=MAX_TOKENS,
        )
        assistant_message = response.choices[0].message

        if not assistant_message.tool_calls:
            answer = assistant_message.content or ""
            messages.append({"role": "assistant", "content": answer})
            return answer

        working_list.append(assistant_message.model_dump(exclude_none=True))

        # Run each tool requested by the model and add its result.
        for tool_call in assistant_message.tool_calls:
            tool_name = tool_call.function.name
            tool_args = json.loads(tool_call.function.arguments)
            if tool_name not in TOOL_FUNCTION_MAPPING:
                raise ValueError(f"Tool '{tool_name}' is not recognized.")
            tool_function = TOOL_FUNCTION_MAPPING[tool_name]
            tool_result = tool_function(**tool_args)
            working_list.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": tool_name,
                "content": str(tool_result),
            })

    raise RuntimeError(f"Agent exceeded the maximum of {max_turns} tool rounds.")
