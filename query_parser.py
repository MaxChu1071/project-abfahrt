import os

from dotenv import load_dotenv
import anthropic
import json
import logging




def extract_filters(question):
    load_dotenv()
    client = anthropic.Anthropic()
    debug_mode = os.environ.get("ENABLE_DEBUG", "").lower() == "true"

    logging.basicConfig(format="%(message)s")
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.DEBUG if debug_mode else logging.INFO)

    tools = [
        {
            "name": "get_province",
            "description": "Finds and ranks Austrian ski areas. Use it when the user wants ski area suggestions. Only Austrian provinces allowed. If the prompt contains a specific mountain (valley), or a skiing area find the province its located in. If the prompt requests a certain number of ski areas, add this to max_results. Do not call this for places outside austria",
            "input_schema": {
                "type": "object",
                "properties": {
                    "province": {
                        "type": "string",
                        "enum": ["Vienna", "Lower Austria", "Upper Austria", "Carinthia", "Styria", "Salzburg", "Tyrol",
                                 "Vorarlberg", "Burgenland"],
                        "description": "The Austrian province",
                    },
                    "max_results": {
                        "type": "integer",
                        "description": "The maximum number of results to return later",
                    }
                },
                "required": [],
            },
        },
    ]



    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        tools=tools,
        messages=[{"role": "user", "content": question}],
    )

    logger.debug("Question: %s", question)
    logger.debug("Stop reason: %s", response.stop_reason)
    logger.debug("Content: %s", response.content)
    logger.debug("Usage: %s", response.usage)

    if response.stop_reason != "tool_use":
        return None
    tool_use = next(block for block in response.content if block.type == "tool_use")
    return tool_use.input


if __name__ == "__main__":
    questions = [
        "Ich will 3 Skigebiete in der Nähe von Filzmoos finden",
        "I want to go skiing in Carinthia",
        "What's the weather in Vienna?",
        "3 ski areas in Bavaria",
    ]
    for question in questions:
        filters = extract_filters(question)
        if filters is None:
            print("I'm afraid I can't do that")
        else:
            print(json.dumps(filters))





