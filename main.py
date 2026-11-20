import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionUserMessageParam


def main() -> None:
    load_dotenv()
    api_key: str | None = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("Unable to find or load API key")
    client: OpenAI = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser: argparse.ArgumentParser = argparse.ArgumentParser(description="AI Coding Asstistant")
    parser.add_argument("user_prompt", type=str, help="Prompt for your assistant")
    parser.add_argument("--verbose", action="store_true", help="Enables verbose output")
    args = parser.parse_args()

    messages: list[ChatCompletionUserMessageParam] = [
        {
            "role": "user", "content": str(args.user_prompt)
        },
    ]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )
    if not response.usage:
        raise RuntimeError("Unable to process request or query API")


    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        print("Respone:")
        print(response.choices[0].message.content)

    if not args.verbose:
        print("Response:")
        print(response.choices[0].message.content)

if __name__ == "__main__":
    main()
